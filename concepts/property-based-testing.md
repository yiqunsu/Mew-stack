---
title: 基于属性的测试
aliases: [Property-Based Testing, PBT, QuickCheck]
status: candidate
sources: ["[[2026-11-11-lauren-tan-all-code-is-slop]]"]
related: ["[[formal-verification]]", "[[cheap-rigor]]", "[[runtime-verification]]"]
harness: [coding]
tags: [testing, verification]
created: 2026-12-03
updated: 2026-12-03
---

# 基于属性的测试（Property-Based Testing）

## 一句话
不写具体的测试用例，而是写"对所有输入都应该成立的性质"，让框架随机生成大量输入去找反例，并自动把反例缩小到最简形式。

## 展开
- 普通测试：`sort([3,1,2]) == [1,2,3]`，只覆盖你想到的情况。
- PBT：`对任意数组 arr，sort(arr) 是有序的，且长度不变`，框架会尝试成百上千个输入。
- **缩小（shrinking）**：找到失败输入后，自动把它缩到最小，方便定位。
- 用到 UI 上：随机生成用户操作序列（点击、输入、导航），检查 UI 性质（例如"永远不出现两个弹窗叠加"）。这接近 fuzzing。
- 它介于普通测试和形式化验证之间：比例子测试覆盖更广，比形式化验证便宜。

## 例子
```ts
import fc from 'fast-check';

test('sort is ordered and preserves length', () => {
  fc.assert(fc.property(fc.array(fc.integer()), arr => {
    const s = sort(arr);
    return s.length === arr.length &&
           s.every((x, i) => i === 0 || s[i - 1] <= x);
  }));
});
```

## 各家视角
### 来源：[[2026-11-11-lauren-tan-all-code-is-slop]]
她提到用一个基于属性的 UI 测试库抓到了一些 UI bug。转录为 "Duckbill"，疑为 Bombadil（转录不确定）。背景补充：Bombadil 是 Antithesis 开源的工具，会自动探索 Web UI 并检查用时序逻辑描述的性质。这一点需要看视频确认。

## 相关的既有思想
背景补充：
- 起源于 Haskell 的 **QuickCheck**（Koen Claessen & John Hughes，2000）。
- 各语言实现：fast-check（JS/TS）、Hypothesis（Python）、proptest（Rust）。

## 我的疑问
- 怎么为业务逻辑想出好的"性质"？常见套路有往返性（encode/decode）、不变量、与简单参考实现对比（oracle）。

## 实验想法
- [ ] 找项目里一个纯函数（解析、序列化、排序），用 fast-check 或 Hypothesis 写 3 条性质，看能否发现新 bug。
