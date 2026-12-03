---
title: 验证闭环
aliases: [Verification Loop, 运行时验证, Runtime Verification, Agent Can Run the Code, 验证产物, Verification Artifacts, Review Evidence not Diffs, 功能地图, Feature Map, Shared Vocabulary]
status: candidate
sources: ["[[2026-11-11-lauren-tan-all-code-is-slop]]"]
related: ["[[inverted-trust-pyramid]]", "[[deterministic-guardrails]]", "[[rigorous-verification]]", "[[software-factory]]"]
merged_from: [runtime-verification, verification-artifacts, feature-map]
harness: [coding]
tags: [verification, code-review, tooling, agentic-engineering]
created: 2026-12-03
updated: 2026-12-03
---

*Verification Loop*

<!-- 概念卡是上层的概念层：它会不断吸收新来源、融合相近的卡，越长越丰满。只吸收，不评判；讨论放到 discussions/。 -->

## 一句话
让 agent 自己运行代码、观察结果并拿出证据，人只需看证据而不必读 diff：能运行 → 有共同的功能词汇 → 产出验证产物，构成一个闭环。

## 展开
这是 [[inverted-trust-pyramid|倒金字塔信任模型]] 第 3 层中偏日常的部分；更强的验证手段见 [[rigorous-verification|严谨验证]]。

### 1. 能运行：运行时验证（Runtime Verification）
- 给 agent 一种真正运行代码、操作界面、观察结果的手段，让它自己闭环验证，而不是写完就交。
- 没有运行手段的 agent 只能"猜"代码对不对；有了它，就能写 → 运行 → 观察 → 修正，自己完成循环。
- 关键基础设施：
  - **Chrome DevTools Protocol（CDP）**：Chrome 和 Electron 暴露的调试协议，可以程序化点击、读取 DOM、截图、采集性能数据。Puppeteer 和 Playwright 底层都基于它。
  - **自定义 CLI**：把常用的验证动作（启动应用、打开某页面、截图、读日志）封装成命令。agent 不必每次临时写脚本，省 token，而且 CLI 本身可以测试。

```bash
# 假想的项目内验证 CLI
app-verify launch --profile clean
app-verify open chat --id demo
app-verify type "hello" --measure-latency
app-verify screenshot --out artifacts/chat.png
```

### 2. 共同词汇：功能地图（Feature Map）
- 给所有用户可见的功能建一份快照式清单，让人和 agent 用同一套名字指代同一个功能。
- 解决的问题：你说"修一下侧边栏的切换"，agent 不知道你指的是哪个组件、哪个状态。
- 作为共享词汇：每个功能都有稳定的 ID、入口和预期行为。
- 作为验证清单：快照可以对比改动前后，发现意外的回归。
- 具体格式和生成方式在转录中没有展开，以下是推测性的实现。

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

### 3. 拿出证据：验证产物（Verification Artifacts）
- 代码量大到人看不过来时，review 的对象从 diff 变成证据：agent 拿出录屏、截图、测试报告或证明来说明"我做对了"。
- 读 diff 是在**推断**行为，看证据是在**观察**行为，后者更快也更可靠。
- PR 模板可以把"附上验证产物"变成必填项。

## 例子
PR 描述中的验证一节：
```md
## Verification
- [x] 录屏：切换 3 个对话（feature: chat.switcher），输入无延迟（附 mp4）
- [x] 截图：深色模式下的新设置页（feature: settings.theme）
- [x] `pnpm test`：全部通过，新增 4 个用例
```

## 各家视角
### 来源：[[2026-11-11-lauren-tan-all-code-is-slop|All Code Is Slop (Except Mine)]]
- 运行时验证是给 agent 运行代码的手段，例如 CDP；他们还做了 agent 复用的自定义 CLI，以节省 token 并提升可测试性。
- Feature map 对用户可见的功能做快照，提供共享词汇。
- Code review 已转向检查验证产物，例如录屏和截图；她团队的大部分产品代码不再需要人类深度 review。

## 相关的既有思想
背景补充：
- 学术上的 "runtime verification" 特指在运行时检查执行轨迹是否满足形式化性质，含义比这里更窄。
- Playwright MCP、Chrome DevTools MCP 等现成工具也能提供运行代码、操作界面的能力。
- **DDD 的通用语言（Ubiquitous Language）**：团队与代码使用同一套领域词汇。
- **视觉回归测试**（如 Storybook + Chromatic）：用截图快照发现 UI 回归。
- **Proof-carrying code**：代码附带可被机器检查的正确性证明，是"拿出证据"的形式化极端。

## 实验想法
- [ ] 为一个 Web 项目写一个最小的 verify 脚本（启动、打开页面、截图），在 CLAUDE.md 里要求 agent 改完 UI 后必须运行它。
- [ ] 给一个小项目手写 10 条 feature map，之后给 agent 下任务时只用 feature ID 指代功能，看沟通效率的变化。
- [ ] 在 CLAUDE.md 或 PR 模板中要求 agent 每个 UI 改动都附截图，观察一周 review 时间的变化。
