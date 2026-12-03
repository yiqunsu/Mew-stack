---
title: 软件工厂
aliases: [Software Factory, 先修内循环，再造外循环, Inner Loop Before Outer Loop, Don't Automate Slop, Outer Loop, Agent Orchestration]
status: candidate
sources: ["[[2026-11-11-lauren-tan-all-code-is-slop]]"]
related: ["[[inverted-trust-pyramid]]", "[[deterministic-guardrails]]", "[[verification-loop]]", "[[rigorous-verification]]"]
merged_from: [inner-loop-before-outer-loop]
harness: [coding]
tags: [agentic-engineering, automation, orchestration]
created: 2026-12-03
updated: 2026-12-03
---

*Software Factory*

<!-- 概念卡是上层的概念层：它会不断吸收新来源、融合相近的卡，越长越丰满。只吸收，不评判；讨论放到 discussions/。 -->

## 一句话
编排成百上千个 agent 自动接任务、开 PR、合并、发版；前提是单个 agent 的内循环已经可信，因为自动化会放大循环的质量。

## 展开
### 1. 内循环与外循环
- **内循环（inner loop）**：单个 agent 完成一个任务的"写 → 检查 → 修正 → 验证"闭环，质量由 [[deterministic-guardrails|确定性护栏]] 和 [[verification-loop|验证闭环]] 决定。
- **外循环（outer loop）**：编排大量 agent 自动接任务、开 PR、合并、发版，也就是软件工厂本身。

### 2. 核心原则：先修内循环，再造外循环（Inner Loop Before Outer Loop）
- 自动化会放大循环的质量：如果内循环产出的是 slop，把它编排成成百上千个 agent 只会更快、更贵地产出更多 slop。
- 顺序：先把 [[inverted-trust-pyramid|倒金字塔信任模型]] 的第 1–3 层做扎实，让内循环在无人监督时也可信，再做外循环。
- 判断标准：在不看 diff、只看验证产物的情况下，是否敢合并单个 agent 的 PR。敢，就到了建工厂的时候。

### 3. 信任是工厂的地基
- 软件工厂的本质是**信任**：不是盲目信任，而是通过投资 agent 的环境（代码库与验证）挣来的信任。

## 例子
她团队的外循环：每次发版，自动启动一批 cloud agent，像真实用户一样 fuzz 应用、找 bug、开修复 PR 并自动合并。

## 各家视角
### 来源：[[2026-11-11-lauren-tan-all-code-is-slop|All Code Is Slop (Except Mine)]]
- 她把高产出称为"软件工厂"，但强调本质是信任："not blind trust"，信任来自投资 agent 的环境，搭起这套东西花了约六个月。
- 先修好代码库和验证；自动化一个产出 slop 的循环"just produces more slop"，还更费 token。
- 外循环通过 GrokBot connector 启动 Cursor cloud agent，编排成百上千个 agent。
- 成果：GrokBot 团队约 11,000 个 PR 进入生产，回滚率约 0.5%；大多数产品代码已不再需要人类深度 review。
- 她的开源项目 [Noodle](https://github.com/poteto/noodle)（MIT）是一个基于 skills 的 agent 编排工具。

## 相关的既有思想
背景补充：
- Bill Gates 的说法：自动化一个高效的流程会放大效率，自动化一个低效的流程会放大低效。
- 精益生产中"先稳定流程，再提速"。

## 实验想法
- [ ] 定义自己的内循环质量指标（例如"一次通过 CI 且无需人工修改的 PR 比例"），先记录基线。
- [ ] 读 Noodle 的源码，理解外循环的编排结构。
