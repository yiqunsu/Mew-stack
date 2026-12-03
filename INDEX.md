# INDEX

## Harness 谱系

Mew-stack 收集的各条 harness 路径。本节由人工维护：新增路径需要用户确认，每个来源和概念都要出现在对应路径下。

### `coding`：软件工程 harness
让 agent 写出可信的代码，并逐步走向自动化的软件工厂。
- **走向软件工厂**：[[2026-11-11-lauren-tan-all-code-is-slop]]
  - 总纲：[[inverted-trust-pyramid]]
  - 前提：[[codebase-as-agent-input]]
  - 金字塔第 1–2 层：[[deterministic-guardrails]]
  - 金字塔第 3 层：[[verification-loop]]、[[rigorous-verification]]
  - 下一步：[[software-factory]]

### `general`：跨路径通用
（暂无。某个概念被验证在多条路径上都成立时，由用户决定把它标为 general。）

## 来源

<!-- 下方表格由 `python3 scripts/mew.py build` 自动生成，请勿手改。 -->
<!-- mew:sources:start -->
| 日期 | 作者 | 标题 | 类型 | Harness | 可靠性 |
|---|---|---|---|---|---|
| 2026-11-11 | Lauren Tan (poteto) | [[2026-11-11-lauren-tan-all-code-is-slop\|All Code Is Slop (Except Mine)]] | talk | coding | 机器转录 |
<!-- mew:sources:end -->

## 概念

<!-- 下方表格由 `python3 scripts/mew.py build` 自动生成，请勿手改。 -->
<!-- mew:concepts:start -->
| 概念 | English | 状态 | Harness | 来源数 | 已融合 | 更新 |
|---|---|---|---|---|---|---|
| [[codebase-as-agent-input\|代码库是 agent 的输入]] | Codebase as Garden | candidate | coding | 1 | 0 | 2026-12-03 |
| [[deterministic-guardrails\|确定性护栏]] | Deterministic Guardrails | candidate | coding | 1 | 5 | 2026-12-03 |
| [[inverted-trust-pyramid\|倒金字塔信任模型]] | Inverted Trust Pyramid | candidate | coding | 1 | 0 | 2026-12-03 |
| [[rigorous-verification\|严谨验证]] | Rigorous Verification | candidate | coding | 1 | 4 | 2026-12-03 |
| [[software-factory\|软件工厂]] | Software Factory | candidate | coding | 1 | 1 | 2026-12-03 |
| [[verification-loop\|验证闭环]] | Verification Loop | candidate | coding | 1 | 3 | 2026-12-03 |
<!-- mew:concepts:end -->

## 讨论

（暂无，见 `discussions/README.md`）

## 原则

（暂无，见 `principles/README.md`）

## 实验

（暂无，见 `experiments/README.md`）
