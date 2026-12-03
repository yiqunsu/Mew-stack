# Changelog

All notable changes to Mew-stack are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow
[Semantic Versioning](https://semver.org/) as adapted for a knowledge base:

- **MAJOR**: incompatible changes to structure or rules (for example, a directory reorganization)
- **MINOR**: new features, new harness paths, or a batch of new sources
- **PATCH**: fixes and small additions

Before 1.0.0 the structure is still settling, so incompatible structure
changes bump MINOR instead of MAJOR. 1.0.0 marks a stable structure.

## [Unreleased]

## [0.4.0] - 2026-12-04

Website: the knowledge base is published at https://yiqunsu.github.io/Mew-stack/,
with all notes moved into `vault/`.

### Added
- Licenses: CC BY 4.0 for the notes (`LICENSE`) and MIT for the code (`scripts/LICENSE`),
  with a license badge in the README
- Website at https://yiqunsu.github.io/Mew-stack/, built with Quartz from `vault/`
  and deployed to GitHub Pages on every push to `main`, with Mew-stack colours,
  icon and styles
- Home page with a generated knowledge dashboard: counts, card statuses, overall
  maturity and a card for each harness path
- A page for each harness path (`vault/harness/`): a hand-curated lineage plus
  generated lists of its sources and concept cards

### Changed
- All knowledge moved into `vault/`, which is both the Obsidian vault and the
  website's content; tools, rules and configuration stay at the repository root
- INDEX.md split into the home page, the harness path pages, and generated
  `index.md` pages for sources and concepts
- Folder guides renamed from `README.md` to `index.md`, and `_templates/` to
  `vault/templates/`
- `mew check` reads harness paths from `vault/harness/` and checks that each
  path page's lineage lists all of its sources and concept cards
- Sidebar explorer ordered like the knowledge pyramid, with an icon for each
  section, larger section titles than page titles, and the current page shown
  as a highlighted pill
- Body wikilinks show the page's Chinese title instead of its file name, and
  pages no longer repeat their title as a `#` heading; `mew check` enforces both
- Before 1.0.0, incompatible structure changes bump MINOR instead of MAJOR
- CI uses `actions/checkout@v7` and `actions/setup-python@v7`, which run on Node.js 24

## [0.3.0] - 2026-12-04

Guardrails: the rules in CLAUDE.md become automated checks.

### Added
- `scripts/mew.py` with `check`, `build`, `lint-commits` and `lint-msg` commands
- `check` validates frontmatter, harness values, wikilinks, merged cards, the
  curated harness map, and whether generated sections are up to date
- `build` generates the source and concept tables in INDEX.md and the badges
  and knowledge snapshot in README.md
- GitHub Actions workflow that runs `check` and lints commit messages on every
  push and pull request
- Optional git hooks (`scripts/install-hooks.sh`) that run the same checks locally
- `.rule/tooling.md` describing when agents run each command
- Obsidian dashboard (DASHBOARD.md) built on the Dataview plugin

### Changed
- INDEX.md tables are generated instead of maintained by hand
- `/ingest` and the merge procedure finish with `build` and `check`

## [0.2.0] - 2026-12-04

Presentation: a README and project files that make the repository easy for
people to understand.

### Added
- Original banner artwork (`assets/banner.svg`)
- Redesigned README: badges, table of contents, architecture and workflow
  diagrams, quick start, knowledge snapshot, roadmap
- CHANGELOG.md and versioned releases
- Issue templates (ingest request, idea) and a pull request template

## [0.1.0] - 2026-12-03

First version of the knowledge base.

### Added
- Knowledge pyramid: `sources/`, `concepts/`, `principles/`, `experiments/`, `stack/`
- `/ingest` skill that turns a talk or article into a source note and concept cards
- First source: Lauren Tan, *All Code Is Slop (Except Mine)*, distilled into six
  upper-level concept cards under the `coding` harness path
- `discussions/` for comparing approaches without judging sources
- Agent rules split into always-on red lines (CLAUDE.md) and on-demand files (`.rule/`)
- English conventions for commits, pull requests and issues

[Unreleased]: https://github.com/yiqunsu/Mew-stack/compare/v0.4.0...HEAD
[0.4.0]: https://github.com/yiqunsu/Mew-stack/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/yiqunsu/Mew-stack/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/yiqunsu/Mew-stack/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/yiqunsu/Mew-stack/releases/tag/v0.1.0
