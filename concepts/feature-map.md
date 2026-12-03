---
title: 功能地图
aliases: [Feature Map, Shared Vocabulary]
status: candidate
sources: ["[[2026-11-11-lauren-tan-all-code-is-slop]]"]
related: ["[[runtime-verification]]", "[[verification-artifacts]]"]
harness: [coding]
tags: [verification, documentation, agentic-engineering]
created: 2026-12-03
updated: 2026-12-03
---

# 功能地图（Feature Map）

## 一句话
给所有用户可见的功能建一份快照式清单，让人和 agent 用同一套名字指代同一个功能，也能据此检查改动有没有破坏其他功能。

## 展开
- 解决的问题：你说"修一下侧边栏的切换"，agent 不知道你指的是哪个组件、哪个状态。
- 作为共享词汇：每个功能都有稳定的 ID、入口和预期行为。
- 作为验证清单：快照可以对比改动前后，发现意外的回归。
- 具体格式和生成方式在转录中没有展开，以下是推测性的实现。

## 例子
```yaml
# feature-map.yaml（推测性示例）
chat.switcher:
  entry: 侧边栏 → 对话列表
  expect: 点击后 100ms 内切换，保留滚动位置
  screenshot: artifacts/feature-map/chat-switcher.png
settings.theme:
  entry: 设置 → 外观
  expect: 深色/浅色即时切换，不闪烁
```

## 各家视角
### 来源：[[2026-11-11-lauren-tan-all-code-is-slop]]
Feature map 对用户可见的功能做快照，提供共享词汇。

## 相关的既有思想
背景补充：
- **DDD 的通用语言（Ubiquitous Language）**：团队与代码使用同一套领域词汇。
- **视觉回归测试**（如 Storybook + Chromatic）：用截图快照发现 UI 回归。

## 我的疑问
- 功能地图由谁维护？能否让 agent 在每次改动功能时自动更新它，并让 CI 检查是否同步？

## 实验想法
- [ ] 给一个小项目手写 10 条 feature map，之后给 agent 下任务时只用 feature ID 指代功能，看沟通效率是否提升。
