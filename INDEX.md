# INDEX

## Harness 谱系

Mew-stack 收集的各条 harness 路径。新增路径需要用户确认。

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

| 日期 | 作者 | 标题 | 类型 | Harness | 可靠性 |
|---|---|---|---|---|---|
| 2026-11-11 | Lauren Tan | [[2026-11-11-lauren-tan-all-code-is-slop\|All Code Is Slop (Except Mine)]] | talk | coding | 机器转录 |

## 概念

| 概念 | 状态 | 来源数 | 主题 |
|---|---|---|---|
| [[inverted-trust-pyramid]] 倒金字塔信任模型 | candidate | 1 | 总纲 |
| [[codebase-as-agent-input]] 代码库是 agent 的输入 | candidate | 1 | 前提 |
| [[deterministic-guardrails]] 确定性护栏（含纠正即检查、禁用细微模式、目录即上下文、报错信息即 prompt、注释是逃生舱口） | candidate | 1 | guardrails |
| [[verification-loop]] 验证闭环（含运行时验证、功能地图、验证产物） | candidate | 1 | verification |
| [[rigorous-verification]] 严谨验证（含严谨变便宜、形式化验证、基于属性的测试、状态图） | candidate | 1 | verification |
| [[software-factory]] 软件工厂（含先修内循环，再造外循环） | candidate | 1 | automation |

## 讨论

（暂无，见 `discussions/README.md`）

## 原则

（暂无，见 `principles/README.md`）

## 实验

（暂无，见 `experiments/README.md`）
