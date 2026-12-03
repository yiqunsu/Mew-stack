---
title: 状态图
aliases: [Statecharts, State Machines, Harel Statecharts]
status: candidate
sources: ["[[2026-11-11-lauren-tan-all-code-is-slop]]"]
related: ["[[verification-artifacts]]", "[[formal-verification]]"]
harness: [coding]
tags: [modeling, code-review, ui]
created: 2026-12-03
updated: 2026-12-03
---

# 状态图（Statecharts）

## 一句话
把 UI 或系统的行为画成带层级和并行区域的状态机，人 review 一张图远比 review 几百行代码快，也更容易发现遗漏的状态和转移。

## 展开
- 普通状态机在状态多时会爆炸；statecharts 增加了**层级状态**（嵌套）、**并行区域**和**历史状态**，让复杂行为也能画清楚。
- 作为 review 工具：让 agent 从代码中提取状态机并可视化，人只需要检查图是否符合预期，例如"加载失败时有没有重试按钮""取消之后回到哪个状态"。
- 从**用户视角**画（用户看到什么、能做什么），而不是从实现视角画，更容易发现产品层面的漏洞。

## 例子
```mermaid
stateDiagram-v2
  [*] --> Idle
  Idle --> Sending: submit
  Sending --> Streaming: first token
  Sending --> Error: network fail
  Streaming --> Idle: done
  Streaming --> Idle: cancel
  Error --> Sending: retry
```

## 各家视角
### 来源：[[2026-11-11-lauren-tan-all-code-is-slop]]
她的 pstack 插件中有一个 State Chart skill，从用户视角把状态机可视化，方便 review。

## 相关的既有思想
背景补充：
- David Harel, *Statecharts: A Visual Formalism for Complex Systems*（1987）。
- JS 生态的 **XState** 可以直接用 statecharts 编写可执行逻辑并可视化。

## 我的疑问
- 是让代码本身就用状态机写（XState），还是只在 review 时从代码中提取状态图？

## 实验想法
- [ ] 挑项目里一个复杂组件，让 agent 提取出 mermaid 状态图，检查有没有遗漏的状态或转移。
- [ ] 读 poteto/plugins 中相关的 skill，看她是怎么写的。
