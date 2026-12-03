---
title: 运行时验证
aliases: [Runtime Verification, Agent Can Run the Code]
status: candidate
sources: ["[[2026-11-11-lauren-tan-all-code-is-slop]]"]
related: ["[[verification-artifacts]]", "[[feature-map]]", "[[inverted-trust-pyramid]]"]
harness: [coding]
tags: [verification, tooling, agentic-engineering]
created: 2026-12-03
updated: 2026-12-03
---

# 运行时验证（Runtime Verification）

## 一句话
给 agent 一种真正运行代码、操作界面、观察结果的手段，让它自己闭环验证，而不是写完就交。

## 展开
- 没有运行手段的 agent 只能"猜"代码对不对；有了它，就能写 → 运行 → 观察 → 修正，自己完成循环。
- 关键基础设施：
  - **Chrome DevTools Protocol（CDP）**：Chrome 和 Electron 暴露的调试协议，可以程序化点击、读取 DOM、截图、采集性能数据。Puppeteer 和 Playwright 底层都基于它。
  - **自定义 CLI**：把常用的验证动作（启动应用、打开某页面、截图、读日志）封装成命令。好处是 agent 不必每次临时写脚本，省 token，而且 CLI 本身可以测试。

## 例子
```bash
# 假想的项目内验证 CLI
app-verify launch --profile clean
app-verify open chat --id demo
app-verify type "hello" --measure-latency
app-verify screenshot --out artifacts/chat.png
```

## 各家视角
### 来源：[[2026-11-11-lauren-tan-all-code-is-slop]]
运行时验证是给 agent 运行代码的手段，例如 CDP；他们还做了 agent 复用的自定义 CLI，以节省 token 并提升可测试性。

## 相关的既有思想
背景补充：
- 学术上的 "runtime verification" 特指在运行时检查执行轨迹是否满足形式化性质，含义比这里更窄。
- Playwright MCP、Chrome DevTools MCP 等现成工具也能提供类似能力。

## 我的疑问
- 自研 CLI 与直接给 agent 一个 Playwright MCP，各自的取舍是什么？

## 实验想法
- [ ] 为一个 Web 项目写一个最小的 verify 脚本（启动、打开页面、截图），在 CLAUDE.md 里要求 agent 改完 UI 后必须运行它。
