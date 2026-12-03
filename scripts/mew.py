#!/usr/bin/env python3
"""mew: guardrails and generators for the Mew-stack knowledge base.

Usage:
  python3 scripts/mew.py check                 Validate the knowledge base
  python3 scripts/mew.py build                 Regenerate the auto-generated sections
  python3 scripts/mew.py lint-commits [RANGE]  Check commit messages (default: HEAD)
  python3 scripts/mew.py lint-msg FILE         Check one commit message file (git hook)

Every error message says how to fix the problem, so an agent can act on it
directly. Standard library only; Python 3.9+.
"""

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VAULT = ROOT / "vault"  # the Obsidian vault; the website publishes this folder
REPO_SLUG = "yiqunsu/Mew-stack"

SOURCE_TYPES = {"talk", "article", "paper", "repo", "thread"}
RELIABILITY = {"原文", "官方转录", "机器转录", "二手摘要"}
STATUSES = ["candidate", "tested", "evergreen", "rejected"]

SOURCE_FIELDS = ["title", "author", "type", "url", "date", "ingested", "reliability", "harness", "tags"]
CONCEPT_FIELDS = ["title", "aliases", "status", "sources", "related", "harness", "tags", "created", "updated"]

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
KEBAB_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
WIKILINK_RE = re.compile(r"\[\[([^\]]+?)\]\]")

# Folders in vault/ whose notes carry frontmatter. index.md files are folder pages, not notes.
NOTE_DIRS = ["sources", "concepts", "principles", "experiments", "discussions"]
# One page per harness path: vault/harness/<path>.md.
HARNESS_DIR = "harness"
HARNESS_FIELDS = ["title", "summary", "tags"]
# Folders in vault/ that are not part of the knowledge graph (examples and placeholders live here).
LINK_SCAN_EXCLUDE = {"templates"}
# Maturity of a concept card, used for the progress bars on the home page.
STATUS_WEIGHT = {"candidate": 0, "tested": 1, "evergreen": 2}


# --------------------------------------------------------------------------- parsing

def split_frontmatter(text):
    """Return (frontmatter_lines, body) or (None, text) when there is no frontmatter."""
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return None, text
    return text[4:end].splitlines(), text[end + 5:]


def strip_comment(value):
    """Drop a trailing ' # comment' that is outside quotes and brackets."""
    depth, quote = 0, None
    for i, ch in enumerate(value):
        if quote:
            if ch == quote:
                quote = None
        elif ch in "\"'":
            quote = ch
        elif ch == "[":
            depth += 1
        elif ch == "]":
            depth -= 1
        elif ch == "#" and depth == 0 and (i == 0 or value[i - 1].isspace()):
            return value[:i].rstrip()
    return value.strip()


def split_list(inner):
    """Split the inside of an inline list on top-level commas."""
    items, buf, depth, quote = [], "", 0, None
    for ch in inner:
        if quote:
            buf += ch
            if ch == quote:
                quote = None
            continue
        if ch in "\"'":
            quote = ch
        elif ch == "[":
            depth += 1
        elif ch == "]":
            depth -= 1
        elif ch == "," and depth == 0:
            items.append(buf)
            buf = ""
            continue
        buf += ch
    if buf.strip():
        items.append(buf)
    return [unquote(item.strip()) for item in items]


def unquote(value):
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def parse_frontmatter(lines):
    data = {}
    for line in lines:
        if not line.strip() or ":" not in line:
            continue
        key, _, raw = line.partition(":")
        value = strip_comment(raw)
        if value.startswith("[") and value.endswith("]"):
            data[key.strip()] = split_list(value[1:-1])
        else:
            data[key.strip()] = unquote(value)
    return data


def link_target(raw):
    """[[name|alias]], [[name\\|alias]] and [[name#heading]] all point at 'name'."""
    return re.split(r"\\?\||#", raw, maxsplit=1)[0].strip()


def strip_code(text):
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    return re.sub(r"`[^`\n]*`", "", text)


# --------------------------------------------------------------------------- model

class Note:
    def __init__(self, path):
        self.path = path
        self.rel = path.relative_to(ROOT).as_posix()
        self.name = path.stem
        self.kind = path.parent.name
        text = path.read_text(encoding="utf-8")
        lines, self.body = split_frontmatter(text)
        self.has_frontmatter = lines is not None
        self.meta = parse_frontmatter(lines or [])

    def links(self, field):
        return [link_target(m) for item in self.meta.get(field, []) for m in WIKILINK_RE.findall(item)]


def load_notes():
    notes = []
    for d in NOTE_DIRS:
        for p in sorted((VAULT / d).glob("*.md")):
            if p.name != "index.md":
                notes.append(Note(p))
    return notes


def load_harness_pages():
    """Return {path name: Note} for vault/harness/<path>.md."""
    return {p.stem: Note(p) for p in sorted((VAULT / HARNESS_DIR).glob("*.md")) if p.name != "index.md"}


def all_markdown():
    for p in sorted(VAULT.rglob("*.md")):
        parts = p.relative_to(VAULT).parts
        if parts[0] in LINK_SCAN_EXCLUDE or parts[0] == ".obsidian":
            continue
        yield p


def section(text, heading):
    """Return the text of a '## heading' section."""
    m = re.search(r"^## " + re.escape(heading) + r"\n(.*?)(?=^## |\Z)", text, flags=re.S | re.M)
    return m.group(1) if m else ""


def lineage(page):
    """Names linked from the hand-curated「谱系」section of a harness page."""
    return {link_target(m) for m in WIKILINK_RE.findall(strip_code(section(page.body, "谱系")))}


# --------------------------------------------------------------------------- generators

def latest_version():
    m = re.search(r"^## \[(\d+\.\d+\.\d+)\]", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), flags=re.M)
    return m.group(1) if m else "0.0.0"


def badge(label, message, color):
    def esc(s):
        return str(s).replace("-", "--").replace("_", "__").replace(" ", "_")
    return '<img alt="{0}" src="https://img.shields.io/badge/{1}-{2}-{3}">'.format(label, esc(label), esc(message), color)


def cell(text):
    return str(text).replace("|", "\\|")


def gen_sources_table(notes):
    rows = ["| 日期 | 作者 | 标题 | 类型 | Harness | 可靠性 |", "|---|---|---|---|---|---|"]
    for n in sorted((n for n in notes if n.kind == "sources"), key=lambda n: n.meta.get("date", ""), reverse=True):
        m = n.meta
        rows.append("| {} | {} | [[{}\\|{}]] | {} | {} | {} |".format(
            m.get("date", ""), cell(m.get("author", "")), n.name, cell(m.get("title", "")),
            m.get("type", ""), ", ".join(m.get("harness", [])) or "—", m.get("reliability", "")))
    return "\n".join(rows)


def gen_concepts_table(notes, harness=None):
    """All concept cards, or a narrower table of one harness path's cards."""
    if harness is None:
        rows = ["| 概念 | English | 状态 | Harness | 来源数 | 已融合 | 更新 |", "|---|---|---|---|---|---|---|"]
    else:
        rows = ["| 概念 | English | 状态 | 来源数 |", "|---|---|---|---|"]
    concepts = [n for n in notes if n.kind == "concepts" and (harness is None or harness in n.meta.get("harness", []))]
    if not concepts:
        return "（暂无概念卡。）"
    order = {s: i for i, s in enumerate(STATUSES)}
    for n in sorted(concepts, key=lambda n: (order.get(n.meta.get("status"), 9), n.name)):
        m = n.meta
        english = next((a for a in m.get("aliases", []) if re.match(r"^[A-Za-z]", a)), "")
        link = "[[{}\\|{}]]".format(n.name, cell(m.get("title", n.name)))
        if harness is None:
            rows.append("| {} | {} | {} | {} | {} | {} | {} |".format(
                link, cell(english), m.get("status", ""), ", ".join(m.get("harness", [])),
                len(n.links("sources")), len(m.get("merged_from", [])), m.get("updated", "")))
        else:
            rows.append("| {} | {} | {} | {} |".format(link, cell(english), m.get("status", ""), len(n.links("sources"))))
    return "\n".join(rows)


def ordered_paths(pages):
    """Harness paths in display order: specific paths first, general last."""
    return sorted(pages, key=lambda p: (p == "general", p))


def in_path(notes, kind, path):
    return [n for n in notes if n.kind == kind and path in n.meta.get("harness", [])]


def maturity(concepts):
    """Percent of the way from candidate to evergreen, over cards that are not rejected."""
    live = [n for n in concepts if n.meta.get("status") in STATUS_WEIGHT]
    if not live:
        return 0
    return round(100 * sum(STATUS_WEIGHT[n.meta["status"]] for n in live) / (2 * len(live)))


def gen_harness_overview(notes, pages):
    rows = ["| 路径 | 关注的问题 | 来源 | 概念 | 成熟度 |", "|---|---|---|---|---|"]
    for p in ordered_paths(pages):
        con = in_path(notes, "concepts", p)
        rows.append("| [[{}\\|{}]] | {} | {} | {} | {}% |".format(
            p, cell(pages[p].meta.get("title", p)), cell(pages[p].meta.get("summary", "")),
            len(in_path(notes, "sources", p)), len(con), maturity(con)))
    return "\n".join(rows)


def gen_harness_cards(notes, path):
    sources = sorted(in_path(notes, "sources", path), key=lambda n: n.meta.get("date", ""), reverse=True)
    lines = ["### 来源", ""]
    lines += ["- {} · [[{}\\|{}]]（{}）".format(n.meta.get("date", ""), n.name, n.meta.get("title", n.name),
                                             n.meta.get("author", "")) for n in sources] or ["（暂无来源。）"]
    lines += ["", "### 概念卡", "", gen_concepts_table(notes, path)]
    return "\n".join(lines)


def gen_home_dashboard(notes, pages):
    """HTML for the top of the home page. No blank lines, so Markdown keeps it as one HTML block."""
    concepts = [n for n in notes if n.kind == "concepts"]
    n_src = sum(1 for n in notes if n.kind == "sources")
    pct = maturity(concepts)
    circ = 2 * 3.14159 * 42
    status_names = {"candidate": "候选", "tested": "已验证", "evergreen": "常青", "rejected": "不适用"}
    counts = "".join(
        '<span class="mew-status mew-{0}"><b>{1}</b> {2}</span>'.format(
            s, sum(1 for n in concepts if n.meta.get("status") == s), status_names[s])
        for s in STATUSES)
    arc = ('<circle cx="50" cy="50" r="42" class="mew-ring-fill" stroke-dasharray="{:.1f} {:.1f}" '
           'transform="rotate(-90 50 50)"/>'.format(circ * pct / 100, circ)) if pct else ""
    ring = ('<svg class="mew-ring" viewBox="0 0 100 100" role="img" aria-label="成熟度 {0}%">'
            '<circle cx="50" cy="50" r="42" class="mew-ring-track"/>{1}'
            '<text x="50" y="50" class="mew-ring-pct">{0}%</text>'
            '<text x="50" y="66" class="mew-ring-label">成熟度</text></svg>').format(pct, arc)
    cards = []
    for p in ordered_paths(pages):
        con = in_path(notes, "concepts", p)
        m = maturity(con)
        cards.append(
            '<a class="mew-card internal" href="./harness/{0}">'
            '<span class="mew-card-title"><code>{0}</code> {1}</span>'
            '<span class="mew-card-summary">{2}</span>'
            '<span class="mew-card-meta">{3} 个来源 · {4} 张概念卡'
            '<span class="mew-bar"><span style="width:{5}%"></span></span>{5}%</span>'
            '</a>'.format(p, pages[p].meta.get("title", p).split("：", 1)[-1],
                          pages[p].meta.get("summary", ""), len(in_path(notes, "sources", p)), len(con), m))
    return "\n".join([
        '<div class="mew-dashboard">',
        '<div class="mew-hero">',
        '<div class="mew-hero-text">',
        '<span class="mew-eyebrow">KNOWLEDGE BASE</span>',
        '<span class="mew-headline">{} 张概念卡 · {} 个来源 · {} 条 harness 路径</span>'.format(
            len(concepts), n_src, len(pages)),
        '<span class="mew-statuses">{}</span>'.format(counts),
        '</div>',
        ring,
        '</div>',
        '<div class="mew-cards">',
    ] + cards + ['</div>', '</div>'])


def gen_readme_badges(notes, paths):
    n_src = sum(1 for n in notes if n.kind == "sources")
    n_con = sum(1 for n in notes if n.kind == "concepts")
    parts = [
        badge("version", latest_version(), "ff8fb1"),
        badge("sources", n_src, "b48ead"),
        badge("concepts", n_con, "b48ead"),
        badge("harness paths", len(paths), "b48ead"),
    ]
    if (ROOT / ".github/workflows/check.yml").exists():
        parts.append('<a href="https://github.com/{0}/actions/workflows/check.yml">'
                     '<img alt="check" src="https://github.com/{0}/actions/workflows/check.yml/badge.svg"></a>'
                     .format(REPO_SLUG))
    if (ROOT / "LICENSE").exists():
        parts.append('<a href="LICENSE"><img alt="license" '
                     'src="https://img.shields.io/badge/license-CC_BY_4.0-6c757d"></a>')
    parts.append('<img alt="last commit" src="https://img.shields.io/github/last-commit/{0}?color=6c757d">'
                 .format(REPO_SLUG))
    return "<p align=\"center\">\n" + "\n".join(parts) + "\n</p>"


def gen_readme_snapshot(notes, paths):
    rows = ["| Harness 路径 | 来源 | 概念 |", "|---|---|---|"]
    for p in ordered_paths(paths):
        rows.append("| [`{0}`](vault/harness/{0}.md) | {1} | {2} |".format(
            p, len(in_path(notes, "sources", p)), len(in_path(notes, "concepts", p))))
    counts = {s: sum(1 for n in notes if n.kind == "concepts" and n.meta.get("status") == s) for s in STATUSES}
    status_line = "概念卡状态：" + " · ".join("`{}` {}".format(s, counts[s]) for s in STATUSES)
    return "\n".join(rows) + "\n\n" + status_line


def generated_blocks(notes, pages):
    blocks = {
        "README.md": {"badges": gen_readme_badges(notes, pages), "snapshot": gen_readme_snapshot(notes, pages)},
        "vault/index.md": {"dashboard": gen_home_dashboard(notes, pages)},
        "vault/sources/index.md": {"sources": gen_sources_table(notes)},
        "vault/concepts/index.md": {"concepts": gen_concepts_table(notes)},
        "vault/harness/index.md": {"paths": gen_harness_overview(notes, pages)},
    }
    for p, page in pages.items():
        blocks[page.rel] = {"cards": gen_harness_cards(notes, p)}
    return blocks


def replace_block(text, name, content):
    pattern = re.compile(r"(<!-- mew:{0}:start -->\n).*?(<!-- mew:{0}:end -->)".format(name), flags=re.S)
    if not pattern.search(text):
        raise KeyError(name)
    return pattern.sub(lambda m: m.group(1) + content + "\n" + m.group(2), text)


def render(notes):
    """Return {path: new_text} for every file with generated blocks."""
    out = {}
    for rel, blocks in generated_blocks(notes, load_harness_pages()).items():
        text = (ROOT / rel).read_text(encoding="utf-8")
        for name, content in blocks.items():
            text = replace_block(text, name, content)
        out[rel] = text
    return out


# --------------------------------------------------------------------------- checks

class Report:
    def __init__(self):
        self.errors, self.warnings = [], []

    def error(self, where, msg):
        self.errors.append("{}: {}".format(where, msg))

    def warn(self, where, msg):
        self.warnings.append("{}: {}".format(where, msg))


def check_notes(notes, r, paths):
    names = {n.name for n in notes}
    sources = {n.name for n in notes if n.kind == "sources"}
    concepts = {n.name for n in notes if n.kind == "concepts"}

    for n in notes:
        if not KEBAB_RE.match(n.name):
            r.error(n.rel, "file name must be lowercase kebab-case (see .rule/writing.md).")
        if not n.has_frontmatter:
            r.error(n.rel, "missing frontmatter; copy the fields from the matching file in vault/templates/.")
            continue
        m = n.meta

        if n.kind in ("sources", "concepts"):
            required = SOURCE_FIELDS if n.kind == "sources" else CONCEPT_FIELDS
            for f in required:
                if f not in m:
                    r.error(n.rel, "missing frontmatter field '{}'; see vault/templates/{}.md.".format(f, n.kind[:-1]))
            harness = m.get("harness", [])
            for h in harness:
                if h not in paths:
                    r.error(n.rel, "harness '{}' is not a harness path ({}); each path is a page in vault/harness/. "
                                   "Use an existing path, or propose a new one to the user (see .rule/harness.md)."
                            .format(h, ", ".join(paths)))

        if n.kind == "sources":
            if m.get("type") not in SOURCE_TYPES:
                r.error(n.rel, "type must be one of {}.".format(", ".join(sorted(SOURCE_TYPES))))
            if m.get("reliability") not in RELIABILITY:
                r.error(n.rel, "reliability must be one of {}.".format("、".join(sorted(RELIABILITY))))
            for f in ("date", "ingested"):
                if f in m and not DATE_RE.match(m[f]):
                    r.error(n.rel, "{} must be YYYY-MM-DD.".format(f))
            if DATE_RE.match(m.get("date", "")) and not n.name.startswith(m["date"]):
                r.error(n.rel, "file name must start with the date field ({}); see .rule/writing.md.".format(m["date"]))
            if not m.get("harness"):
                r.warn(n.rel, "harness is empty; ask the user to confirm a path (see .rule/harness.md).")

        if n.kind == "concepts":
            if m.get("status") not in STATUSES:
                r.error(n.rel, "status must be one of {}.".format(" | ".join(STATUSES)))
            if not m.get("harness"):
                r.error(n.rel, "harness must not be empty for a concept card; use a page name from vault/harness/.")
            for f in ("created", "updated"):
                if f in m and not DATE_RE.match(m[f]):
                    r.error(n.rel, "{} must be YYYY-MM-DD.".format(f))
            for s in n.links("sources"):
                if s not in sources:
                    r.error(n.rel, "sources links to [[{}]], which is not a file in sources/.".format(s))
            if not n.links("sources"):
                r.error(n.rel, "sources is empty; every concept card needs at least one source.")
            for rel in n.links("related"):
                if rel not in concepts:
                    r.error(n.rel, "related links to [[{}]], which is not a concept card.".format(rel))
            for old in m.get("merged_from", []):
                if old in names:
                    r.error(n.rel, "merged_from lists '{}', but that file still exists; delete it and repoint its links "
                                   "(see the merge procedure in .rule/knowledge-layers.md).".format(old))


def check_links(r):
    files = list(VAULT.rglob("*.md"))
    # [[name]] and path-style [[folder/name]] are both valid link targets.
    existing = {p.stem for p in files} | {p.relative_to(VAULT).with_suffix("").as_posix() for p in files}
    merged = {}
    for n in load_notes():
        for old in n.meta.get("merged_from", []):
            merged[old] = n.name
    for p in all_markdown():
        rel = p.relative_to(ROOT).as_posix()
        text = p.read_text(encoding="utf-8")
        body = strip_code(split_frontmatter(text)[1])
        if re.search(r"^# ", body, flags=re.M):
            r.error(rel, "remove the '# ...' heading; the page title comes from the frontmatter title "
                         "(see .rule/writing.md).")
        for raw in WIKILINK_RE.findall(body):
            if not re.search(r"\\?\|", raw):
                r.error(rel, "[[{}]] has no display name; write [[{}|中文名]] so readers see a title, "
                             "not a file name (see .rule/writing.md).".format(raw, link_target(raw)))
        for raw in WIKILINK_RE.findall(strip_code(text)):
            target = link_target(raw)
            if target in existing:
                continue
            if target in merged:
                r.error(rel, "[[{}]] was merged into [[{}]]; link to the new card instead.".format(target, merged[target]))
            else:
                r.error(rel, "broken wikilink [[{}]]; create the note or fix the name.".format(target))


def check_harness_pages(notes, pages, r):
    for name, page in pages.items():
        if not KEBAB_RE.match(name):
            r.error(page.rel, "harness page names must be lowercase kebab-case, e.g. coding.md.")
        for f in HARNESS_FIELDS:
            if f not in page.meta:
                r.error(page.rel, "missing frontmatter field '{}'; see .rule/harness.md.".format(f))
        if "## 谱系" not in page.body:
            r.error(page.rel, "missing the「## 谱系」section, the hand-curated map of this path.")
    for n in notes:
        if n.kind not in ("sources", "concepts"):
            continue
        for h in n.meta.get("harness", []):
            if h in pages and n.name not in lineage(pages[h]):
                r.error(pages[h].rel, "[[{}]] is missing from「谱系」; add it where it fits in this path "
                                      "(this section is curated by hand, see .rule/harness.md).".format(n.name))


def check_generated(notes, r):
    try:
        rendered = render(notes)
    except KeyError as e:
        r.error("generated blocks", "markers for '{}' are missing; restore <!-- mew:{}:start --> and "
                                    "<!-- mew:{}:end --> (see .rule/tooling.md).".format(*[e.args[0]] * 3))
        return
    for rel, text in rendered.items():
        if (ROOT / rel).read_text(encoding="utf-8") != text:
            r.error(rel, "generated sections are out of date; run: python3 scripts/mew.py build")


def cmd_check():
    notes = load_notes()
    pages = load_harness_pages()
    r = Report()
    check_notes(notes, r, list(pages))
    check_links(r)
    check_harness_pages(notes, pages, r)
    check_generated(notes, r)
    for w in r.warnings:
        print("warning: " + w)
    for e in r.errors:
        print("error: " + e)
    n_src = sum(1 for n in notes if n.kind == "sources")
    n_con = sum(1 for n in notes if n.kind == "concepts")
    print("mew check: {} sources, {} concepts, {} error(s), {} warning(s)".format(
        n_src, n_con, len(r.errors), len(r.warnings)))
    return 1 if r.errors else 0


def cmd_build():
    changed = []
    for rel, text in render(load_notes()).items():
        path = ROOT / rel
        if path.read_text(encoding="utf-8") != text:
            path.write_text(text, encoding="utf-8")
            changed.append(rel)
    print("mew build: " + (", ".join(changed) + " updated" if changed else "already up to date"))
    return 0


# --------------------------------------------------------------------------- commit messages

def lint_message(msg):
    """Return a list of problems with one commit message (see .rule/git.md)."""
    lines = [l for l in msg.splitlines() if not l.startswith("#")]
    while lines and not lines[-1].strip():
        lines.pop()
    if not lines or not lines[0].strip():
        return ["empty commit message"]
    subject = lines[0]
    if subject.startswith(("Merge branch", "Merge pull request", "Revert \"", "fixup!", "squash!")):
        return []
    problems = []
    if len(subject) > 72:
        problems.append("subject is {} characters; keep it under 50 (72 at most).".format(len(subject)))
    if not subject[0].isupper():
        problems.append("subject must start with a capital letter.")
    if subject.endswith("."):
        problems.append("subject must not end with a period.")
    if re.search(r"[\u4e00-\u9fff]", msg):
        problems.append("commit messages are written in English; refer to notes by their English file names.")
    if len(lines) > 1 and lines[1].strip():
        problems.append("leave a blank line between the subject and the body.")
    for i, line in enumerate(lines[2:], start=3):
        if len(line) > 72 and "://" not in line:
            problems.append("body line {} is {} characters; wrap at 72.".format(i, len(line)))
    return problems


def cmd_lint_commits(rng):
    if re.match(r"^0+\.\.", rng):  # first push of a branch: only the head commit
        rng = rng.split("..", 1)[1] + "~1.." + rng.split("..", 1)[1]
    args = ["git", "log", "--format=%H%x00%B%x01"]
    args += [rng] if ".." in rng else ["-1", rng]
    out = subprocess.run(args, cwd=ROOT, capture_output=True, text=True, check=True).stdout
    failed = 0
    for entry in filter(None, (e.strip("\n") for e in out.split("\x01"))):
        sha, _, msg = entry.partition("\x00")
        problems = lint_message(msg)
        if problems:
            failed += 1
            print("{} {}".format(sha[:7], msg.splitlines()[0] if msg else ""))
            for p in problems:
                print("  error: " + p)
    print("mew lint-commits: {} commit(s) with problems".format(failed))
    return 1 if failed else 0


def cmd_lint_msg(path):
    problems = lint_message(Path(path).read_text(encoding="utf-8"))
    for p in problems:
        print("error: " + p)
    if problems:
        print("See .rule/git.md for the commit message format.")
    return 1 if problems else 0


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd = argv[1]
    if cmd == "check":
        return cmd_check()
    if cmd == "build":
        return cmd_build()
    if cmd == "lint-commits":
        return cmd_lint_commits(argv[2] if len(argv) > 2 else "HEAD")
    if cmd == "lint-msg" and len(argv) > 2:
        return cmd_lint_msg(argv[2])
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
