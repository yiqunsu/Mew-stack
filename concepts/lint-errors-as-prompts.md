---
title: 报错信息即 prompt
aliases: [Lint Errors as Prompts, Instructive Error Messages]
status: candidate
sources: ["[[2026-11-11-lauren-tan-all-code-is-slop]]"]
related: ["[[ban-nuanced-patterns]]", "[[corrections-become-checks]]", "[[comments-as-escape-hatch]]"]
harness: [coding]
tags: [agentic-engineering, lint, dx]
created: 2026-12-03
updated: 2026-12-03
---

# 报错信息即 prompt（Lint Errors as Prompts）

## 一句话
lint 报错信息要写成给 agent 的修复指导：不只说"不许"，还要说清"该怎么做"。它是在**恰当的时间、恰当的位置**投放的上下文。

## 展开
- AGENTS.md 里的规则要和整个上下文争夺注意力，而且是在 agent 犯错**之前**说的。
- lint 报错出现在 agent **刚犯错的那一刻**，精确指向那一行，而且 agent 必须处理它才能通过检查。
- 所以报错信息的质量直接决定 agent 的修复质量。只写 "X is not allowed"，agent 往往会找最近的绕路方案；写明根本修复方法，它就会走正路。

## 例子
```js
// ❌ 只禁止
message: 'setTimeout is not allowed.'

// ✅ 指向根本修复
message:
  'Do not use timers to coordinate UI state. ' +
  'If you are waiting for an external model to update, ' +
  'subscribe via useExternalStore(). ' +
  'See docs/patterns/external-state.md.'
```
写法要点：说明为什么禁止、给出替代 API、指向示例代码。

## 各家视角
### 来源：[[2026-11-11-lauren-tan-all-code-is-slop]]
她强调 lint 规则的报错信息要指向根本修复，而不是让 agent 自己找绕路。

## 相关的既有思想
背景补充：
- Elm 和 Rust 编译器以"友好且有指导性的报错"闻名，Elm 有专门的文章讲编译器报错的设计。

## 我的疑问
- 报错信息该写多长？太长会不会被 agent 截断或忽略？

## 实验想法
- [ ] 对同一条 lint 规则，分别用"只禁止"和"指向修复"两种报错信息，各让 agent 修 5 次同类违规，对比修复质量。
