---
title: 代码库是 agent 的输入
aliases: [Codebase as Garden, Codebase as Agent Input, Pattern Propagation]
status: candidate
sources: ["[[2026-11-11-lauren-tan-all-code-is-slop]]"]
related: ["[[inverted-trust-pyramid]]", "[[ban-nuanced-patterns]]", "[[comments-as-escape-hatch]]"]
harness: [coding]
tags: [agentic-engineering, code-quality, tech-debt]
created: 2026-12-03
updated: 2026-12-03
---

# 代码库是 agent 的输入（Codebase as Garden）

## 一句话
agent 会模仿它在代码库里看到的模式，所以代码库的质量会被复制和放大到之后生成的每一行代码里。

## 展开
- 机制：agent 写代码前会搜索和阅读相邻代码，把它们当作示例（in-context learning）。好模式会被复制，坏模式也一样。
- 放大效应：产量从每轮 review 约 3 个 PR 变成约 300 个时，一个反模式的扩散速度也随之放大。
- 推论：在 agent 时代，代码整洁不再是审美问题，而是**生成质量的上游变量**。技术债的"利息"从线性增长变成复利增长。

## 例子
代码库里有一处 `// eslint-disable-next-line` 加 `setTimeout` 的 hack，下一个 agent 遇到类似问题时，很可能搜到它并照抄，于是同一个 hack 出现第二处、第三处。

## 各家视角
### 来源：[[2026-11-11-lauren-tan-all-code-is-slop]]
花园比喻：护栏是新代码赖以生长的"混凝土地基"；反模式和技术债像杂草，会被下一个 agent 复制，所以代码库要保持"pristine"。

## 相关的既有思想
背景补充：
- **破窗理论**（The Pragmatic Programmer）：一处腐坏会引来更多腐坏。agent 让这个效应更加直接。
- **童子军规则**：离开时让代码比来时更干净。

## 我的疑问
- 遗留代码库无法一次清理干净时，能不能把"坏区域"隔离起来（例如用目录和 lint 规则标记为 legacy），防止 agent 从中取样？

## 实验想法
- [ ] 在项目中故意保留一个反模式，让 agent 做 3 个相关任务，观察它被复制了几次；清除之后再做一次，对比结果。
