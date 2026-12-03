# INDEX

## Harness 谱系

Mew-stack 收集的各条 harness 路径。新增路径需要用户确认。

### `coding`：软件工程 harness
让 agent 写出可信的代码，并逐步走向自动化的软件工厂。
- **走向软件工厂**：[[2026-11-11-lauren-tan-all-code-is-slop]]
  - 骨架：[[inverted-trust-pyramid]]、[[corrections-become-checks]]、[[inner-loop-before-outer-loop]]
  - 代码库护栏：[[codebase-as-agent-input]]、[[ban-nuanced-patterns]]、[[directory-as-context]]、[[comments-as-escape-hatch]]、[[lint-errors-as-prompts]]
  - 验证：[[verification-artifacts]]、[[runtime-verification]]、[[feature-map]]、[[formal-verification]]、[[property-based-testing]]、[[statecharts]]、[[cheap-rigor]]

### `general`：跨路径通用
（暂无。某个概念被验证在多条路径上都成立时，由用户决定把它标为 general。）

## 来源

| 日期 | 作者 | 标题 | 类型 | Harness | 可靠性 |
|---|---|---|---|---|---|
| 2026-11-11 | Lauren Tan | [[2026-11-11-lauren-tan-all-code-is-slop\|All Code Is Slop (Except Mine)]] | talk | coding | 机器转录 |

## 概念

| 概念 | 状态 | 来源数 | 主题 |
|---|---|---|---|
| [[inverted-trust-pyramid]] 倒金字塔信任模型 | candidate | 1 | guardrails |
| [[codebase-as-agent-input]] 代码库是 agent 的输入 | candidate | 1 | code-quality |
| [[ban-nuanced-patterns]] 禁用细微模式 | candidate | 1 | api-design |
| [[directory-as-context]] 目录即上下文 | candidate | 1 | architecture |
| [[comments-as-escape-hatch]] 注释是逃生舱口 | candidate | 1 | code-quality |
| [[lint-errors-as-prompts]] 报错信息即 prompt | candidate | 1 | lint |
| [[corrections-become-checks]] 纠正即检查 | candidate | 1 | workflow |
| [[verification-artifacts]] 验证产物 | candidate | 1 | code-review |
| [[runtime-verification]] 运行时验证 | candidate | 1 | verification |
| [[feature-map]] 功能地图 | candidate | 1 | verification |
| [[formal-verification]] 形式化验证 | candidate | 1 | formal-methods |
| [[property-based-testing]] 基于属性的测试 | candidate | 1 | testing |
| [[statecharts]] 状态图 | candidate | 1 | modeling |
| [[cheap-rigor]] 严谨变便宜 | candidate | 1 | economics |
| [[inner-loop-before-outer-loop]] 先修内循环，再造外循环 | candidate | 1 | automation |

## 讨论

（暂无，见 `discussions/README.md`）

## 原则

（暂无，见 `principles/README.md`）

## 实验

（暂无，见 `experiments/README.md`）
