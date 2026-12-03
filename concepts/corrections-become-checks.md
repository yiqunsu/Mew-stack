---
title: 纠正即检查
aliases: [Corrections Become Checks, Nothing Left to Review]
status: candidate
sources: ["[[2026-11-11-lauren-tan-all-code-is-slop]]"]
related: ["[[inverted-trust-pyramid]]", "[[lint-errors-as-prompts]]", "[[ban-nuanced-patterns]]"]
harness: [coding]
tags: [agentic-engineering, workflow, code-review]
created: 2026-12-03
updated: 2026-12-03
---

# 纠正即检查（Corrections Become Checks）

## 一句话
每一次你在 review 中纠正 agent，都把这次纠正变成一条确定性检查，或者通过架构让这类错误不再可能出现，直到没有什么需要人来 review。

## 展开
- 这是倒金字塔的**操作方式**：不是事先设计好所有规则，而是从真实的错误中一条条长出来。
- review 评论是一次性的，只对这一个 PR 生效；检查是永久的，对之后所有 PR 生效。
- 判断标准：同一类纠正第二次出现时，就必须固化。

## 例子
工作流：
1. review 时发现 agent 又用了 `any`
2. 不留评论，而是开启 `@typescript-eslint/no-explicit-any`，并写好有指导性的报错信息
3. 让 agent 修复全仓库的现有违规
4. 从此这类评论再也不需要了

## 各家视角
### 来源：[[2026-11-11-lauren-tan-all-code-is-slop]]
每一次纠正都要变成确定性检查，或者通过 API/架构设计消除，直到"nothing left to review"。她的这套环境是在约六个月里逐步搭起来的。

## 相关的既有思想
背景补充：
- **事后复盘（Postmortem）中的"action item"**：不只修复这次事故，还要防止同类事故再发生。
- **Jidoka（自働化）**：丰田生产方式中出现异常就停线并根除原因。

## 我的疑问
- 有些纠正关乎品味（命名、抽象层次），无法变成检查，它们最终去哪里？

## 实验想法
- [ ] 接下来两周，把每一条给 agent 的 review 纠正记录到一个文件里，并标注"可固化 / 不可固化"；周末把可固化的全部做成检查。
