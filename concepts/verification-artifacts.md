---
title: 验证产物
aliases: [Verification Artifacts, Review Evidence not Diffs]
status: candidate
sources: ["[[2026-11-11-lauren-tan-all-code-is-slop]]"]
related: ["[[runtime-verification]]", "[[feature-map]]", "[[statecharts]]"]
harness: [coding]
tags: [code-review, verification, agentic-engineering]
created: 2026-12-03
updated: 2026-12-03
---

# 验证产物（Verification Artifacts）

## 一句话
代码量大到人看不过来时，review 的对象从 diff 变成证据：agent 必须拿出录屏、截图、测试报告或证明来说明"我做对了"。

## 展开
- 读 diff 是在**推断**行为，看证据是在**观察**行为，后者更快也更可靠。
- 这要求 agent 有能力运行代码并产出证据（见 [[runtime-verification]]）。
- PR 模板可以把"附上验证产物"变成必填项。

## 例子
PR 描述中的验证一节：
```md
## Verification
- [x] 录屏：切换 3 个对话，输入无延迟（附 mp4）
- [x] 截图：深色模式下的新设置页
- [x] `pnpm test`：全部通过，新增 4 个用例
```

## 各家视角
### 来源：[[2026-11-11-lauren-tan-all-code-is-slop]]
Code review 已转向检查验证产物，例如录屏和截图；她团队的大部分产品代码不再需要人类深度 review。

## 相关的既有思想
背景补充：
- **Proof-carrying code**：代码附带可被机器检查的正确性证明，是这个思想的形式化极端。

## 我的疑问
- 证据也可能是"挑出来的"：录屏只展示成功路径，怎么防止？

## 实验想法
- [ ] 在 CLAUDE.md 或 PR 模板中要求 agent 每个 UI 改动都附截图，观察一周 review 时间的变化。
