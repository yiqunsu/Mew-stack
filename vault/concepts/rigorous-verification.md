---
title: 严谨验证
aliases: [Rigorous Verification, 严谨变便宜, Cheap Rigor, Golden Age of Software Testing, Verification Token Budget, 形式化验证, Formal Verification, TLA+, Lean, Model Checking, 基于属性的测试, Property-Based Testing, PBT, QuickCheck, 状态图, Statecharts, State Machines, Harel Statecharts]
status: candidate
sources: ["[[2026-11-11-lauren-tan-all-code-is-slop]]"]
related: ["[[inverted-trust-pyramid]]", "[[verification-loop]]", "[[software-factory]]"]
merged_from: [cheap-rigor, formal-verification, property-based-testing, statecharts]
harness: [coding]
tags: [verification, testing, formal-methods, modeling, economics]
created: 2026-12-03
updated: 2026-12-03
---

*Rigorous Verification*

<!-- 概念卡是上层的概念层：它会不断吸收新来源、融合相近的卡，越长越丰满。只吸收，不评判；讨论放到 discussions/。 -->

## 一句话
形式化验证、基于属性的测试、状态图这些严谨方法早就存在，过去因为人力成本太高而少有人用；agent 让它们变得便宜，于是成了验证 agent 代码的有力手段。

## 展开
这是 [[inverted-trust-pyramid|倒金字塔信任模型]] 第 3 层中更强的部分；日常的运行与取证见 [[verification-loop|验证闭环]]。

### 1. 核心论点：严谨变便宜（Cheap Rigor）
- 这些技术都不新。一项技术过去被判定为"不值得"，往往是基于人写代码的成本；agent 改变了成本结构，这个判断需要重新做一遍。所以现在被称为软件测试的"黄金时代"。
- 推论 1：值得把**更多 token 预算花在验证上**，而不只是花在生成上。
- 推论 2：值得重新翻一遍"理论上很好但太贵"的工程实践清单，例如：
  - 每个模块都写 TLA+ 规格
  - 对所有解析器和序列化函数做 PBT
  - 维护完整的视觉回归快照
  - 变异测试（mutation testing）：检查测试本身的质量

### 2. 方法一：形式化验证（Formal Verification）
- 用数学方法检查系统设计或算法在**所有**情况下都满足某些性质，而不是只测试几个例子。
- **模型检查（TLA+ / TLC）**：用 TLA+ 描述系统的状态和状态转移，由模型检查器穷举所有状态和事件交错顺序，检查不变量是否始终成立。擅长并发和分布式竞态。TLA+ 由 Leslie Lamport 设计。
- **定理证明（Lean）**：Lean 既是函数式语言也是证明助手，可以写出由机器检查的数学证明，证明算法对任意输入都正确。
- 适用场景：状态多、交错多、靠测试难以覆盖的地方，例如同步协议、通知去重、缓存一致性、虚拟列表的滚动计算。
- 它检查的是规格；规格与实现之间仍有距离，所以它是验证手段之一，而不是银弹。

```tla
\* 跨设备通知：已读状态不会被撤销（示意代码，并非来自演讲）
VARIABLES read
NoResurrection == \A n \in Notifs : read[n] => [](read[n])
```

### 3. 方法二：基于属性的测试（Property-Based Testing）
- 不写具体的测试用例，而是写"对所有输入都应该成立的性质"，让框架随机生成大量输入去找反例，并自动把反例缩小到最简形式（shrinking）。
- 普通测试：`sort([3,1,2]) == [1,2,3]`，只覆盖你想到的情况；PBT：`对任意数组 arr，sort(arr) 是有序的，且长度不变`，框架会尝试成百上千个输入。
- 用到 UI 上：随机生成用户操作序列（点击、输入、导航），检查 UI 性质（例如"永远不出现两个弹窗叠加"），接近 fuzzing。
- 它介于普通测试和形式化验证之间：比例子测试覆盖更广，比形式化验证便宜。

```ts
import fc from 'fast-check';

test('sort is ordered and preserves length', () => {
  fc.assert(fc.property(fc.array(fc.integer()), arr => {
    const s = sort(arr);
    return s.length === arr.length &&
           s.every((x, i) => i === 0 || s[i - 1] <= x);
  }));
});
```

### 4. 方法三：状态图（Statecharts）
- 把 UI 或系统的行为画成带层级和并行区域的状态机，人 review 一张图远比 review 几百行代码快，也更容易发现遗漏的状态和转移。
- 普通状态机在状态多时会爆炸；statecharts 增加了**层级状态**（嵌套）、**并行区域**和**历史状态**，让复杂行为也能画清楚。
- 作为 review 工具：让 agent 从代码中提取状态机并可视化，人只检查图是否符合预期，例如"加载失败时有没有重试按钮""取消之后回到哪个状态"。
- 从**用户视角**画（用户看到什么、能做什么），而不是从实现视角画，更容易发现产品层面的漏洞。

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

## 例子
同一个"跨设备已读同步"功能，可以组合使用三种方法：
- 用 TLA+ 验证同步协议在任意事件交错下都不会让已读变回未读
- 用 PBT 随机生成多设备的操作序列，测试真实实现
- 用状态图从用户视角画出"未读 → 已读 → 归档"的流转，交给人 review

## 各家视角
### 来源：[[2026-11-11-lauren-tan-all-code-is-slop|All Code Is Slop (Except Mine)]]
- 她引用 Cindy（转录未给出姓氏）的推文：半年前不信任 agent 是因为会合进微妙 bug，缺的是验证；现在她每天约 70% 的 token 花在验证上。作者说这些技术都不新，agent 让昂贵但标准的测试手段变得负担得起。
- 他们用 TLA+ 对跨设备通知做模型检查，用 Lean 证明某些剪枝算法，还对自研虚拟列表库检查闪烁和抖动。找到了"不少 bug"，她也说这"not a silver bullet"。
- 她提到用一个基于属性的 UI 测试库抓到了一些 UI bug。转录为 "Duckbill"，疑为 Bombadil（转录不确定）。背景补充：Bombadil 是 Antithesis 开源的工具，会自动探索 Web UI 并检查用时序逻辑描述的性质。
- 她的 pstack 插件中有一个 State Chart skill，从用户视角把状态机可视化，方便 review。

## 相关的既有思想
背景补充：
- **杰文斯悖论**：效率提升反而让用量上升。验证变便宜之后，人们会做更多验证。
- AWS 在 2014 年前后公开分享过用 TLA+ 发现 DynamoDB、S3 等系统设计 bug 的经验。
- PBT 起源于 Haskell 的 **QuickCheck**（Koen Claessen & John Hughes，2000）；各语言实现有 fast-check（JS/TS）、Hypothesis（Python）、proptest（Rust）。
- David Harel, *Statecharts: A Visual Formalism for Complex Systems*（1987）；JS 生态的 **XState** 可以直接用 statecharts 编写可执行逻辑并可视化。
- 入门资源：Hillel Wayne 的 *Learn TLA+*（learntla.com）、*Functional Programming in Lean*。

## 实验想法
- [ ] 统计自己一周的 agent 使用中，生成和验证各占多少 token 或时间。
- [ ] 学完 learntla.com 的入门部分，为自己项目里一个有并发的小模块写一个 TLA+ 规格并跑 TLC。
- [ ] 找项目里一个纯函数（解析、序列化、排序），用 fast-check 或 Hypothesis 写 3 条性质，看能否发现新 bug。
- [ ] 挑项目里一个复杂组件，让 agent 提取出 mermaid 状态图，检查有没有遗漏的状态或转移。
- [ ] 读 poteto/plugins 中相关的 skill，看她是怎么写的。
