---
title: 注释是逃生舱口
aliases: [Comments as Escape Hatch, Ban Comments]
status: candidate
sources: ["[[2026-11-11-lauren-tan-all-code-is-slop]]"]
related: ["[[lint-errors-as-prompts]]", "[[codebase-as-agent-input]]", "[[corrections-become-checks]]"]
harness: [coding]
tags: [agentic-engineering, code-quality]
created: 2026-12-03
updated: 2026-12-03
---

# 注释是逃生舱口（Comments as Escape Hatch）

## 一句话
在 agent 写代码的场景下，注释常常不是在解释代码，而是在为 hack 辩护；它会过时、无法强制执行，还会被下一个 agent 当作"这样做是允许的"的证据。

## 展开
她给出的注释三宗罪：
1. **会过时**：代码改了，注释没改。
2. **无法强制执行**：注释只是文字，没有检查会去执行它。
3. **是逃生舱口**：agent 可以写一句"这里必须这样做，因为……"来合理化偷懒，`eslint-disable` 加理由注释就是典型。

此外，agent 被纠正后会过度矫正（over-rotate），文档和 rules 里的话也可能被它过度泛化。

对策：禁止绝大多数注释；需要表达的约束改用 lint 规则和类型来表达。

## 例子
agent 写出来的典型"辩护式注释"：
```ts
// Use setTimeout to wait for the VS Code model to settle before React re-renders.
setTimeout(() => setValue(model.getValue()), 0);
```
问题的根源是命令式模型与声明式渲染的冲突，正确修复应在架构层（例如提供一个订阅式的桥接 API），而不是计时器补丁。

## 各家视角
### 来源：[[2026-11-11-lauren-tan-all-code-is-slop]]
GrokBot 中 agent 用 `setTimeout`、`requestAnimationFrame`、`requestIdleCallback` 打补丁，造成 GC 压力和卡顿，还写注释辩护。他们禁止了约 99% 的注释。

## 相关的既有思想
背景补充：
- Robert C. Martin《Clean Code》："注释是代码表达失败的补偿"。
- 反面观点：John Ousterhout《A Philosophy of Software Design》认为注释对描述**接口和设计意图**很重要。两者的矛盾值得思考。

## 我的疑问
- 剩下那 1% 的注释是什么？"为什么这样设计"这类信息应该放在哪里：ADR、commit message，还是代码里？
- 可以用 lint 规则禁止注释吗？如何允许例外（如 JSDoc）？

## 实验想法
- [ ] 在 agent 最近生成的 20 个 PR 中统计注释，把每条注释分类为"解释意图 / 辩护 hack / 重复代码"，看看比例。
