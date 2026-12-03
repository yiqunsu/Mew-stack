---
title: 目录即上下文
aliases: [Directory as Context, Architectural Boundaries, Dependency Boundaries]
status: candidate
sources: ["[[2026-11-11-lauren-tan-all-code-is-slop]]"]
related: ["[[ban-nuanced-patterns]]", "[[inverted-trust-pyramid]]", "[[codebase-as-agent-input]]"]
harness: [coding]
tags: [architecture, agentic-engineering, electron]
created: 2026-12-03
updated: 2026-12-03
---

# 目录即上下文（Directory as Context）

## 一句话
用目录结构表达"这段代码运行在哪里、可以依赖什么"，再用依赖图分析器把这些边界变成会让 CI 失败的硬约束。

## 展开
- 目录名本身就是给 agent 的上下文：agent 打开 `electron-main/` 下的文件时，立刻知道这是主进程环境。
- 光有目录名还不够，agent 仍可能跨界 import。所以要用依赖图分析把"禁止 A 依赖 B"变成确定性检查。
- 这是一种**机器可执行的架构文档**，永远不会过时。

## 例子
背景补充：Electron 有 main 进程（Node 环境，负责窗口和系统调用）与 renderer 进程（浏览器环境，负责 UI）。renderer 误引入重活或主进程逻辑会导致界面卡顿。

```js
// .dependency-cruiser.js
module.exports = {
  forbidden: [{
    name: 'no-main-in-renderer',
    severity: 'error',
    comment: 'Renderer must not import main-process code. Use IPC via src/ipc/.',
    from: { path: '^src/renderer' },
    to:   { path: '^src/electron-main' },
  }],
};
```
类似工具：dependency-cruiser、eslint-plugin-boundaries、Nx module boundaries。

## 各家视角
### 来源：[[2026-11-11-lauren-tan-all-code-is-slop]]
GrokBot 中有 `electron-vendor`、`electron-main` 等顶层目录，用依赖图分析器禁止它们互相 import，防止主线程代码在渲染端造成卡顿。她提到在 Cursor 中见过这种反模式。

## 相关的既有思想
背景补充：
- **Clean Architecture / Hexagonal Architecture** 的依赖规则（内层不依赖外层）。
- **ArchUnit**（Java）：用测试来断言架构约束。

## 我的疑问
- 目录应该按运行环境、业务领域还是层级划分？三者冲突时以什么为主？

## 实验想法
- [ ] 给一个现有项目加上 dependency-cruiser，先只写 1–2 条规则，看看已有多少违规。
