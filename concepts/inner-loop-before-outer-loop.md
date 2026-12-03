---
title: 先修内循环，再造外循环
aliases: [Inner Loop Before Outer Loop, Software Factory, Don't Automate Slop]
status: candidate
sources: ["[[2026-11-11-lauren-tan-all-code-is-slop]]"]
related: ["[[inverted-trust-pyramid]]", "[[corrections-become-checks]]", "[[runtime-verification]]"]
harness: [coding]
tags: [agentic-engineering, automation, orchestration]
created: 2026-12-03
updated: 2026-12-03
---

# 先修内循环，再造外循环（Inner Loop Before Outer Loop）

## 一句话
自动化会放大循环的质量：如果单个 agent 的"写 → 检查 → 修正 → 验证"内循环产出的是 slop，把它编排成成百上千个 agent 只会更快、更贵地产出更多 slop。

## 展开
- **内循环（inner loop）**：单个 agent 完成一个任务的闭环，质量由代码库护栏和验证手段决定。
- **外循环（outer loop）/ 软件工厂**：编排大量 agent 自动接任务、开 PR、合并、发版。
- 顺序：先把倒金字塔的第 1–3 层做扎实，让内循环在无人监督时也可信，再做外循环。
- 判断标准：在不看 diff、只看验证产物的情况下，你是否敢合并单个 agent 的 PR？如果不敢，就还没到建工厂的时候。

## 例子
她团队的外循环：每次发版，自动启动一批 cloud agent，像真实用户一样 fuzz 应用、找 bug、开修复 PR 并自动合并。

## 各家视角
### 来源：[[2026-11-11-lauren-tan-all-code-is-slop]]
先修好代码库和验证；自动化一个产出 slop 的循环"just produces more slop"，还更费 token。外循环通过 GrokBot connector 启动 Cursor cloud agent，编排成百上千个 agent。她的开源项目 [Noodle](https://github.com/poteto/noodle)（MIT）是一个基于 skills 的 agent 编排工具。

## 相关的既有思想
背景补充：
- Bill Gates 的说法：自动化一个高效的流程会放大效率，自动化一个低效的流程会放大低效。
- 精益生产中"先稳定流程，再提速"。

## 我的疑问
- 怎么度量内循环"够好了"？回滚率、需要人工修改的 PR 比例，还是其他指标？

## 实验想法
- [ ] 定义自己的内循环质量指标（例如"一次通过 CI 且无需人工修改的 PR 比例"），先记录基线。
- [ ] 读 Noodle 的源码，理解外循环的编排结构。
