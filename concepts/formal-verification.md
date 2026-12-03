---
title: 形式化验证
aliases: [Formal Verification, TLA+, Lean, Model Checking]
status: candidate
sources: ["[[2026-11-11-lauren-tan-all-code-is-slop]]"]
related: ["[[property-based-testing]]", "[[cheap-rigor]]", "[[statecharts]]", "[[inverted-trust-pyramid]]"]
harness: [coding]
tags: [verification, formal-methods]
created: 2026-12-03
updated: 2026-12-03
---

# 形式化验证（Formal Verification）

## 一句话
用数学方法检查系统设计或算法在**所有**情况下都满足某些性质，而不是只测试几个例子。

## 展开
两类常用工具：
- **模型检查（TLA+ / TLC）**：用 TLA+ 描述系统的状态和状态转移，由模型检查器穷举所有状态和事件交错顺序，检查不变量是否始终成立。擅长并发和分布式竞态。TLA+ 由 Leslie Lamport 设计。
- **定理证明（Lean）**：Lean 既是函数式语言也是证明助手，可以写出由机器检查的数学证明，证明算法对任意输入都正确。

适用场景：状态多、交错多、靠测试难以覆盖的地方，例如同步协议、通知去重、缓存一致性、虚拟列表的滚动计算。

限制：规格本身可能写错；规格与实现之间存在落差；不是银弹。

## 例子
```tla
\* 跨设备通知：已读状态不会被撤销
VARIABLES read
NoResurrection == \A n \in Notifs : read[n] => [](read[n])
```
（示意代码，并非来自演讲。）

## 各家视角
### 来源：[[2026-11-11-lauren-tan-all-code-is-slop]]
他们用 TLA+ 对跨设备通知做模型检查，用 Lean 证明某些剪枝算法，还对自研虚拟列表库检查闪烁和抖动。找到了"不少 bug"，但她强调这"not a silver bullet"。

## 相关的既有思想
背景补充：
- AWS 在 2014 年前后公开分享过用 TLA+ 发现 DynamoDB、S3 等系统设计 bug 的经验。
- 入门资源：Hillel Wayne 的 *Learn TLA+*（learntla.com）、*Functional Programming in Lean*。

## 我的疑问
- 规格与实现之间的落差怎么弥合？能让 agent 同时维护规格和实现，并检查两者一致吗？

## 实验想法
- [ ] 学完 learntla.com 的入门部分，为自己项目里一个有并发的小模块写一个 TLA+ 规格并跑 TLC。
