---
title: 严谨变便宜
aliases: [Cheap Rigor, Golden Age of Software Testing, Verification Token Budget]
status: candidate
sources: ["[[2026-11-11-lauren-tan-all-code-is-slop]]"]
related: ["[[formal-verification]]", "[[property-based-testing]]", "[[statecharts]]", "[[runtime-verification]]"]
harness: [coding]
tags: [economics, verification, agentic-engineering]
created: 2026-12-03
updated: 2026-12-03
---

# 严谨变便宜（Cheap Rigor）

## 一句话
形式化验证、基于属性的测试、状态机建模这些技术都不新，过去没人用是因为人力成本太高；agent 让它们变得便宜，所以现在是软件测试的黄金时代。

## 展开
- 重新计算性价比：一项技术过去被判定为"不值得"，往往是基于人写代码的成本。agent 改变了成本结构之后，这个判断需要重新做一遍。
- 推论 1：值得把**更多 token 预算花在验证上**，而不是花在生成上。
- 推论 2：值得重新翻一遍"理论上很好但太贵"的工程实践清单。

## 例子
曾被认为太贵、现在值得重新评估的实践：
- 每个模块都写 TLA+ 规格
- 对所有解析器和序列化函数做 PBT
- 维护完整的视觉回归快照
- 变异测试（mutation testing）：检查测试本身的质量

## 各家视角
### 来源：[[2026-11-11-lauren-tan-all-code-is-slop]]
她引用 Cindy（转录未给出姓氏）的推文：半年前不信任 agent 是因为会合进微妙 bug，缺的是验证；现在她每天约 70% 的 token 花在验证上。作者说这些技术都不新，agent 让昂贵但标准的测试手段变得负担得起。

## 相关的既有思想
背景补充：
- **杰文斯悖论**：效率提升反而让用量上升。验证变便宜之后，人们会做更多验证。

## 我的疑问
- 生成与验证的 token 比例，多少才算合理？是否因项目风险等级而不同？

## 实验想法
- [ ] 统计自己一周的 agent 使用中，生成和验证各占多少 token 或时间。
