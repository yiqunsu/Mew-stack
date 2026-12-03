---
title: 可执行层
description: skills、lint 规则与项目模板
---

知识金字塔的最底层，也是约束力最强的一层：知识在这里变成**每次都会自动生效**的东西。

| 目录 | 放什么 | 例子 |
|---|---|---|
| `skills/` | Agent Skills（`SKILL.md` 格式），可在 Claude Code / Cursor / Codex 中使用 | `/review`、`/verify` |
| `lint-rules/` | 可复用的 lint 规则和依赖边界配置 | 禁用 `useEffect`、禁止跨进程 import |
| `templates/` | 新项目脚手架：带好护栏的初始配置 | `AGENTS.md` 骨架、eslint 配置、CI 模板 |

每件资产都应在头部注明它实现了哪条 `principles/` 原则。

> 知识库自身的工具（如 `/ingest`）放在 `.claude/skills/`；`stack/skills/` 放的是**要带到其他项目里用**的 skill。
