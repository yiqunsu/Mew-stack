---
title: Harness 谱系
description: Mew-stack 收集的各条 harness 路径
---

这里的 **Harness** 取广义：包裹在模型外面、决定它能做什么、怎么做、做得好不好的一切东西，包括上下文与提示、工具、约束与护栏、验证手段、记忆、编排方式等。

不同的 harness 走不同的路径。每一条路径就是 Mew 身上的一种"基因"，每条路径有一个主页：上半部分「谱系」由人工整理，下半部分的来源和概念卡由 `mew build` 自动生成。新增路径需要用户确认。

<!-- 下方表格由 `python3 scripts/mew.py build` 自动生成，请勿手改。 -->
<!-- mew:paths:start -->
| 路径 | 关注的问题 | 来源 | 概念 | 成熟度 |
|---|---|---|---|---|
| [[coding\|coding：软件工程 harness]] | 让 agent 写出可信的代码，并逐步走向自动化的软件工厂。 | 1 | 6 | 0% |
| [[general\|general：跨路径通用]] | 在多条路径上都被验证成立的概念。 | 0 | 0 | 0% |
<!-- mew:paths:end -->

成熟度：路径下概念卡从 `candidate`（0）经 `tested`（1）到 `evergreen`（2）的平均进度，不计 `rejected` 的卡。
