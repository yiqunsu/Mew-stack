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
REPO_SLUG = "yiqunsu/Mew-stack"

SOURCE_TYPES = {"talk", "article", "paper", "repo", "thread"}
RELIABILITY = {"原文", "官方转录", "机器转录", "二手摘要"}
STATUSES = ["candidate", "tested", "evergreen", "rejected"]

SOURCE_FIELDS = ["title", "author", "type", "url", "date", "ingested", "reliability", "harness", "tags"]
CONCEPT_FIELDS = ["title", "aliases", "status", "sources", "related", "harness", "tags", "created", "updated"]

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
KEBAB_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
WIKILINK_RE = re.compile(r"\[\[([^\]]+?)\]\]")

# Content directories whose notes carry frontmatter. README.md files are guides, not notes.
NOTE_DIRS = ["sources", "concepts", "principles", "experiments", "discussions"]
# Files that are not part of the knowledge graph (examples and placeholders live here).
LINK_SCAN_EXCLUDE = {"_templates"}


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
        for p in sorted((ROOT / d).glob("*.md")):
            if p.name != "README.md":
                notes.append(Note(p))
    return notes


def all_markdown():
    for p in sorted(ROOT.rglob("*.md")):
        parts = p.relative_to(ROOT).parts
        if parts[0] in LINK_SCAN_EXCLUDE or parts[0].startswith(".git") or parts[0] == ".obsidian":
            continue
        yield p


def index_section(text, heading):
    """Return the text of a '## heading' section of INDEX.md."""
    m = re.search(r"^## " + re.escape(heading) + r"\n(.*?)(?=^## |\Z)", text, flags=re.S | re.M)
    return m.group(1) if m else ""


def harness_paths(index_text):
    return re.findall(r"^### `([a-z0-9-]+)`", index_section(index_text, "Harness 谱系"), flags=re.M)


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


def gen_concepts_table(notes):
    rows = ["| 概念 | English | 状态 | Harness | 来源数 | 已融合 | 更新 |", "|---|---|---|---|---|---|---|"]
    concepts = [n for n in notes if n.kind == "concepts"]
    order = {s: i for i, s in enumerate(STATUSES)}
    for n in sorted(concepts, key=lambda n: (order.get(n.meta.get("status"), 9), n.name)):
        m = n.meta
        english = next((a for a in m.get("aliases", []) if re.match(r"^[A-Za-z]", a)), "")
        rows.append("| [[{}\\|{}]] | {} | {} | {} | {} | {} | {} |".format(
            n.name, cell(m.get("title", n.name)), cell(english), m.get("status", ""),
            ", ".join(m.get("harness", [])), len(n.links("sources")),
            len(m.get("merged_from", [])), m.get("updated", "")))
    return "\n".join(rows)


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
    for p in paths:
        n_src = sum(1 for n in notes if n.kind == "sources" and p in n.meta.get("harness", []))
        n_con = sum(1 for n in notes if n.kind == "concepts" and p in n.meta.get("harness", []))
        rows.append("| `{}` | {} | {} |".format(p, n_src, n_con))
    counts = {s: sum(1 for n in notes if n.kind == "concepts" and n.meta.get("status") == s) for s in STATUSES}
    status_line = "概念卡状态：" + " · ".join("`{}` {}".format(s, counts[s]) for s in STATUSES)
    return "\n".join(rows) + "\n\n" + status_line


def generated_blocks(notes, index_text):
    paths = harness_paths(index_text)
    return {
        "INDEX.md": {"sources": gen_sources_table(notes), "concepts": gen_concepts_table(notes)},
        "README.md": {"badges": gen_readme_badges(notes, paths), "snapshot": gen_readme_snapshot(notes, paths)},
    }


def replace_block(text, name, content):
    pattern = re.compile(r"(<!-- mew:{0}:start -->\n).*?(<!-- mew:{0}:end -->)".format(name), flags=re.S)
    if not pattern.search(text):
        raise KeyError(name)
    return pattern.sub(lambda m: m.group(1) + content + "\n" + m.group(2), text)


def render(notes):
    """Return {path: new_text} for every file with generated blocks."""
    index_text = (ROOT / "INDEX.md").read_text(encoding="utf-8")
    out = {}
    for rel, blocks in generated_blocks(notes, index_text).items():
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
            r.error(n.rel, "missing frontmatter; copy the fields from the matching file in _templates/.")
            continue
        m = n.meta

        if n.kind in ("sources", "concepts"):
            required = SOURCE_FIELDS if n.kind == "sources" else CONCEPT_FIELDS
            for f in required:
                if f not in m:
                    r.error(n.rel, "missing frontmatter field '{}'; see _templates/{}.md.".format(f, n.kind[:-1]))
            harness = m.get("harness", [])
            for h in harness:
                if h not in paths:
                    r.error(n.rel, "harness '{}' is not a path in INDEX.md「Harness 谱系」({}). "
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
                r.error(n.rel, "harness must not be empty for a concept card; use a path from INDEX.md.")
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
    existing = {p.stem for p in ROOT.rglob("*.md") if ".git" not in p.parts}
    merged = {}
    for n in load_notes():
        for old in n.meta.get("merged_from", []):
            merged[old] = n.name
    for p in all_markdown():
        rel = p.relative_to(ROOT).as_posix()
        for raw in WIKILINK_RE.findall(strip_code(p.read_text(encoding="utf-8"))):
            target = link_target(raw)
            if target in existing:
                continue
            if target in merged:
                r.error(rel, "[[{}]] was merged into [[{}]]; link to the new card instead.".format(target, merged[target]))
            else:
                r.error(rel, "broken wikilink [[{}]]; create the note or fix the name.".format(target))


def check_index(notes, r):
    text = (ROOT / "INDEX.md").read_text(encoding="utf-8")
    harness_map = index_section(text, "Harness 谱系")
    listed = {link_target(m) for m in WIKILINK_RE.findall(harness_map)}
    for n in notes:
        if n.kind in ("sources", "concepts") and n.name not in listed:
            r.error("INDEX.md", "[[{}]] is missing from「Harness 谱系」; add it under its harness path "
                                "(this map is curated by hand).".format(n.name))


def check_generated(notes, r):
    try:
        rendered = render(notes)
    except KeyError as e:
        r.error("INDEX.md / README.md", "generated block markers for '{}' are missing.".format(e.args[0]))
        return
    for rel, text in rendered.items():
        if (ROOT / rel).read_text(encoding="utf-8") != text:
            r.error(rel, "generated sections are out of date; run: python3 scripts/mew.py build")


def cmd_check():
    notes = load_notes()
    index_text = (ROOT / "INDEX.md").read_text(encoding="utf-8")
    r = Report()
    check_notes(notes, r, harness_paths(index_text))
    check_links(r)
    check_index(notes, r)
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
