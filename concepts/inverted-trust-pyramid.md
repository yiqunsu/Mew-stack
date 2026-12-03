---
title: 倒金字塔信任模型
aliases: [Inverted Trust Pyramid, Trust Pyramid]
status: candidate
sources: ["[[2026-11-11-lauren-tan-all-code-is-slop]]"]
related: ["[[corrections-become-checks]]", "[[codebase-as-agent-input]]", "[[ban-nuanced-patterns]]", "[[runtime-verification]]", "[[formal-verification]]"]
harness: [coding]
tags: [agentic-engineering, guardrails]
created: 2026-12-03
updated: 2026-12-03
---

# 倒金字塔信任模型（Inverted Trust Pyramid）

## 一句话
约束 agent 时，精力优先投在约束力最强的地方：代码结构 > 确定性检查 > 验证 > 散文规则。

## 展开
| 层 | 手段 | 约束力 |
|---|---|---|
| 1 | API 设计、架构、重构：让错误写法写不出来 | 100% |
| 2 | linter、类型系统、编译器、测试 | 确定性 |
| 3 | 运行时验证、形式化验证 | 高，但有覆盖盲区 |
| 4 | rules / skills / AGENTS.md | 概率性，会被忽视或曲解 |

为什么成立：agent 的输出取决于输入，而代码库是最大的输入。散文规则只是 prompt 里的一段文字，与其他上下文竞争注意力；确定性检查则必然会被执行。

边界：第 4 层并非无用。真正需要**判断力**的事（产品取舍、命名品味、何时打破规则）无法写成规则，只能留在散文层。

## 例子
想要"不要在组件里写 useEffect"：
- ❌ 第 4 层：在 AGENTS.md 写一句"避免使用 useEffect"
- ✅ 第 2 层：ESLint `no-restricted-imports` 禁止导入 `useEffect`
- ✅✅ 第 1 层：框架提供 `useSubscription` 等高层 API，让 effect 根本没有必要出现

## 各家视角
### 来源：[[2026-11-11-lauren-tan-all-code-is-slop]]
这是演讲的骨架。她称之为 "inverse pyramid"，并给出明确建议：把规则变成确定性检查，而不是给 rules 或 agent 的 .md 再加一行。

## 相关的既有思想
背景补充：
- **测试金字塔**（Mike Cohn）：同样是"按成本和可靠性分配投入"的分层思想，只是维度不同。
- **Poka-yoke（防错设计）**：丰田生产方式中通过设计让错误无法发生，对应第 1 层。
- **Shift Left**：把检查尽量前移。

## 我的疑问
- 第 3 层与第 2 层的分界：E2E 测试算第 2 层还是第 3 层？
- 规则从第 4 层下沉到第 2 层的成本，什么时候不值得？

## 实验想法
- [ ] 审计一份现有的 AGENTS.md / CLAUDE.md，给每条规则标注"能下沉到第几层"，统计比例，并把最容易的 3 条改成 lint 规则。
