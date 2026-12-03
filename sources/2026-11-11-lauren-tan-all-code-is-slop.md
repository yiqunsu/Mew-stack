---
title: All Code Is Slop (Except Mine)
author: Lauren Tan (poteto)
type: talk
url: https://ai.engineer/talks/O_zcc6Xl12g-all-code-is-slop-except-mine
date: 2026-11-11
ingested: 2026-12-03
transcript: https://github.com/The-Focus-AI/ai-engineer-code-2026-nov/blob/main/talks/2026-11-11-all-code-is-slop-except-mine/transcript.md
reliability: 机器转录
harness: [coding]
tags: [agentic-engineering, guardrails, verification, code-quality]
---

# All Code Is Slop (Except Mine)

> 一句话论点：想让 agent 大规模产出高质量代码，靠的不是往 `AGENTS.md` 里堆规则，而是投资 agent 的**环境**：代码库本身和验证手段。

⚠️ 转录稿由 ASR 机器生成（Qwen3-ASR），部分专有名词经过推断，已就地标注。

## 背景
- 作者：Lauren Tan，网名 poteto。SpaceX Superintelligence 工程师，在 GrokBot 团队工作；React Compiler 核心团队成员，曾在 Cursor 工作。
- 场合：AI Engineer Code Summit，旧金山，约 17 分钟。
- 产品背景：GrokBot 是一个基于 Electron 的桌面 AI 助手客户端。

## Harness 定位
- 路径：`coding`（软件工程 harness）。
- 方向：**走向软件工厂（software factory）**。先用代码结构、确定性检查和验证手段把单个 agent 的内循环做到可信，再编排成百上千个 agent 组成外循环。她的 harness 重心在**环境**（代码库与验证），而不在提示词。

## 核心主张（按原文顺序）

### 1. 开场
自嘲式提问：谁没觉得别人的代码"都是 slop"？论点是 slop 可以被"炼成金子"。

### 2. Coding machine 与信任
- 她上个月向生产环境合并了约 3,000 个 PR。
- "Coding machine"指产出极高的工程师，例子是 Bret Taylor（据说一个周末重写了 Google 的一整套应用）。
- 工程师的新职责：在大幅提升产量的同时，保持甚至提升质量。
- 她把这称为"软件工厂"，但本质是**信任**："not blind trust"，信任来自投资 agent 的环境。搭起这套东西花了她约六个月。

### 3. 倒金字塔 → [[inverted-trust-pyramid]]
- 第 1–2 层是确定性代码：API 设计、架构、重构、linter、类型系统、编译器、测试。
- 第 3 层是验证：运行时验证和形式化验证，用来抓 bug、检查不变量、核对意图。
- 第 4 层是散文：rules、skills、agents.md，只用于需要判断力的事。
- 理由：agent 根据输入生成输出，代码库是最大的输入之一。与其给 rules 再加一行，不如把规则变成确定性检查。

### 4. 代码库是花园 → [[codebase-as-agent-input]]
- PR 量从每轮 review 约 3 个变成约 300 个（时间范围在转录中不明确）。
- 护栏是新代码赖以生长的"混凝土地基"。
- 反模式和技术债会被下一个 agent 照抄，像杂草一样蔓延，所以代码库要保持"pristine"。

### 5. Dune 与有机架构 → [[ban-nuanced-patterns]]、[[directory-as-context]]
- Dune 是 GrokBot 的客户端框架，被描述为"Electron 版的 Next.js"，沉淀了桌面应用开发的经验。
- 禁用细微模式：产品代码中禁止 `useEffect`，只能在 Dune 的特定 API 内部使用。这类问题因此被"categorically eliminated"。
- 目录即上下文：顶层有 `electron-vendor`、`electron-main` 这样的目录，并用依赖图分析器禁止它们之间互相 import，以防主线程代码在渲染进程中造成卡顿。她提到在 Cursor 中见过这种反模式。

### 6. Agent 与 Markdown → [[comments-as-escape-hatch]]、[[lint-errors-as-prompts]]、[[corrections-become-checks]]
- agent 会利用文档、注释、rules 和 skills 为偷懒找理由，被纠正后又会过度矫正（over-rotate）。
- 定时器例子：VS Code 的命令式风格与 React 的声明式风格冲突时，agent 用 `setTimeout`、`requestAnimationFrame`、`requestIdleCallback` 打补丁，导致 GC 压力和卡顿，还写注释为这些补丁辩护。
- 对策：禁止约 99% 的注释（会过时、无法强制执行、是"escape hatch"）；lint 规则的报错信息要指向根本修复方法。
- 总原则：每一次纠正都要变成确定性检查，或者通过 API/架构设计消除，直到"nothing left to review"。

### 7. 验证 → [[verification-artifacts]]、[[runtime-verification]]、[[feature-map]]、[[formal-verification]]、[[property-based-testing]]
- Code review 的重心转向验证产物（录屏、截图）。
- 运行时验证：给 agent 运行代码的手段，例如 Chrome DevTools Protocol。
- Feature map：给用户可见功能拍快照，建立共享词汇。
- 自定义 CLI：agent 复用它来验证，省 token，CLI 本身也可测试。
- 形式化验证：用 TLA+ 对跨设备通知做模型检查；用 Lean 证明某些剪枝算法；对自研虚拟列表库检查闪烁和抖动。找到"不少 bug"，但"not a silver bullet"。
- 基于属性的 UI 测试：用一个库抓到了一些 UI bug。转录为 "Duckbill"，疑为 **Bombadil**（转录不确定）。

### 8. Token 花在哪里 → [[cheap-rigor]]、[[statecharts]]
- 引用 Cindy（转录未给出姓氏）的一条推文：半年前她不敢信任 agent，因为会合进微妙的 bug，缺的是验证；现在她每天约 70% 的 token 花在验证上。
- 作者说自己的 token 大多花在文档上（转录如此，含义不太清楚）。
- 这些技术都不新；agent 让昂贵但标准的测试手段变得负担得起，是测试的"黄金时代"。
- 她的插件 "Potato stack"（pstack）中有一个 State Chart skill，从用户视角把状态机可视化，方便 review。

### 9. 成果
- GrokBot 团队约 11,000 个 PR 进入生产，基本每天发布一个新的 stable 客户端。
- 10 月约 227 人至少贡献了一个 PR。
- 回滚率约 0.5%，而且相对在下降。
- 启动、打字、开关聊天等性能指标自上线以来稳定并持续改善。仍是 Electron，有性能天花板，但比很多 AI 创业公司的产品快。

### 10. 造软件工厂之前 → [[inner-loop-before-outer-loop]]
- 先修好代码库和验证。自动化一个产出 slop 的循环"just produces more slop"，还更费 token。
- 外循环：通过 GrokBot 的 connector 启动 Cursor cloud agent，编排成百上千个 agent。
- 发版例子：每次发版启动一个 Cursor 项目，像真实用户一样 fuzz 应用、找 bug、开修复 PR 并自动合并。
- 大多数产品代码已不再需要人类深度 review。结尾：turn slop into gold。

## 提到的概念 → 卡片
- [[inverted-trust-pyramid]]：约束 agent 时，精力按"代码 > 确定性检查 > 验证 > 散文"分配
- [[codebase-as-agent-input]]：agent 照抄代码库里的模式，代码库质量决定生成质量
- [[ban-nuanced-patterns]]：需要细致判断才能用对的 API，直接禁掉并封装
- [[directory-as-context]]：用目录结构和依赖边界表达架构
- [[comments-as-escape-hatch]]：注释是 agent 为 hack 辩护的工具
- [[lint-errors-as-prompts]]：报错信息就是在恰当时机投放的 prompt
- [[corrections-become-checks]]：每一次纠正都变成确定性检查
- [[verification-artifacts]]：review 证据，而不是 diff
- [[runtime-verification]]：让 agent 真的跑起来看
- [[feature-map]]：人和 agent 共享的功能词汇表
- [[formal-verification]]：TLA+ / Lean 穷举或证明正确性
- [[property-based-testing]]：写性质而不是写用例
- [[statecharts]]：用状态图 review 行为
- [[cheap-rigor]]：agent 让严谨的方法变便宜
- [[inner-loop-before-outer-loop]]：先修内循环，再自动化外循环

## 引用与外部参考
- 人：Bret Taylor；Cindy（推文）
- 工具/技术：React、Electron、Next.js、VS Code、Cursor（cloud agents）、Chrome DevTools Protocol、TLA+、Lean、agents.md、Bombadil（转录不确定）
- 她的项目：GrokBot（闭源）、Dune（内部框架，未公开）、pstack / [poteto/plugins](https://www.skills.sh/poteto/plugins)、[Noodle](https://github.com/poteto/noodle)（MIT，agent 编排）

## 我的疑问 / 想法
- 3,000 个 PR/月是她个人的数字，11,000 是团队的；这个产量下"人类不再深度 review"的边界在哪里？
- 禁止 99% 的注释：那剩下的 1% 是什么？业务上的"为什么"放在哪里（commit message？ADR？）
- "token 大多花在文档上"和她反对 prose 规则的立场是否矛盾？需要看视频原声确认。
- 去读 poteto/plugins 里的 `principle-*` 系列 skill，作为本笔记的补充来源。
