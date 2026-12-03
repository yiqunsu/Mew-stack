# Changelog

All notable changes to Mew-stack are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow
[Semantic Versioning](https://semver.org/) as adapted for a knowledge base:

- **MAJOR**: incompatible changes to structure or rules (for example, a directory reorganization)
- **MINOR**: new features, new harness paths, or a batch of new sources
- **PATCH**: fixes and small additions

## [Unreleased]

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

[Unreleased]: https://github.com/yiqunsu/Mew-stack/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/yiqunsu/Mew-stack/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/yiqunsu/Mew-stack/releases/tag/v0.1.0
