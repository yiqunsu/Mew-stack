---
title: Mew-stack
description: 一个由 agent 维护、由人做决策的 Agent Harness 知识库
---

<!-- 下方仪表盘由 `python3 scripts/mew.py build` 自动生成，请勿手改。 -->
<!-- mew:dashboard:start -->
<div class="mew-dashboard">
<div class="mew-hero">
<div class="mew-hero-text">
<span class="mew-eyebrow">KNOWLEDGE BASE</span>
<span class="mew-headline">6 张概念卡 · 1 个来源 · 2 条 harness 路径</span>
<span class="mew-statuses"><span class="mew-status mew-candidate"><b>6</b> 候选</span><span class="mew-status mew-tested"><b>0</b> 已验证</span><span class="mew-status mew-evergreen"><b>0</b> 常青</span><span class="mew-status mew-rejected"><b>0</b> 不适用</span></span>
</div>
<svg class="mew-ring" viewBox="0 0 100 100" role="img" aria-label="成熟度 0%"><circle cx="50" cy="50" r="42" class="mew-ring-track"/><text x="50" y="50" class="mew-ring-pct">0%</text><text x="50" y="66" class="mew-ring-label">成熟度</text></svg>
</div>
<div class="mew-cards">
<a class="mew-card internal" href="./harness/coding"><span class="mew-card-title"><code>coding</code> 软件工程 harness</span><span class="mew-card-summary">让 agent 写出可信的代码，并逐步走向自动化的软件工厂。</span><span class="mew-card-meta">1 个来源 · 6 张概念卡<span class="mew-bar"><span style="width:0%"></span></span>0%</span></a>
<a class="mew-card internal" href="./harness/general"><span class="mew-card-title"><code>general</code> 跨路径通用</span><span class="mew-card-summary">在多条路径上都被验证成立的概念。</span><span class="mew-card-meta">0 个来源 · 0 张概念卡<span class="mew-bar"><span style="width:0%"></span></span>0%</span></a>
</div>
</div>
<!-- mew:dashboard:end -->

## 这是什么

Mew-stack 从各路高手那里吸收 Agent Harness 方法论，整理成一个**不断生长的概念层**，经过实践验证后，最终沉淀成**可执行的** skills、规则和模板。

- **agent 负责维护**：摄入来源、整理概念卡、生成索引、运行检查。
- **人负责决策**：哪些概念值得实验、哪些原则值得采纳、卡片如何融合。

梦幻（Mew）是宝可梦的先祖，体内带有所有宝可梦的基因。Mew-stack 想做同样的事：摄取一切有价值的 Agent Harness 方法论，最终融合成一套属于自己的框架。

## 从这里开始读

1. [[harness/index|Harness 谱系]]：这里说的 harness 是什么，目前收集了哪几条路径。
2. [[inverted-trust-pyramid|倒金字塔信任模型]]：`coding` 路径的总纲，其余概念卡都挂在它下面。
3. [[sources/index|来源]] 和 [[concepts/index|概念]]：全部来源笔记和概念卡的列表。

## 知识怎么流动

知识按约束力从弱到强分为四层。只停在概念层的知识是"听说过"，进入可执行层才算"拥有"。

```mermaid
flowchart LR
    S["④ 来源<br/>sources/<br/>原作者说了什么"] --> C["③ 概念层<br/>concepts/<br/>不断吸收、融合"]
    C --> P["② 个人原则<br/>principles/<br/>我的判断与取舍"]
    P --> X["① 可执行资产<br/>stack/<br/>skills · 规则 · 模板"]
    C -. 讨论不同取向 .-> D["discussions/"]
    C -. 在真实项目里验证 .-> E["experiments/"]
    E -. 证据 .-> P
```

**吸收，不评判**：很多方法论没有绝对的对错。来源和概念层只如实记录各家的说法；讨论和取舍放在 [[discussions/index|讨论]]。
