---
title: 禁用细微模式
aliases: [Ban Nuanced Patterns, Categorical Elimination]
status: candidate
sources: ["[[2026-11-11-lauren-tan-all-code-is-slop]]"]
related: ["[[inverted-trust-pyramid]]", "[[lint-errors-as-prompts]]", "[[directory-as-context]]"]
harness: [coding]
tags: [agentic-engineering, api-design, react]
created: 2026-12-03
updated: 2026-12-03
---

# 禁用细微模式（Ban Nuanced Patterns）

## 一句话
如果一个 API 需要细致的判断力才能用对，就不要指望 agent 用对：直接禁掉它，再提供一个只有一种正确用法的高层封装。

## 展开
- "细微"指正确与错误的用法在语法上看起来一样，区别只在语义和上下文里。agent 最不擅长的恰恰是这种判断。
- 做法分两步：(1) 用 lint 规则在产品代码中禁用；(2) 在框架层提供受控的替代 API，原始 API 只允许出现在框架内部。
- 收益是 "categorically eliminated"：不是减少这类 bug，而是让这一整类 bug 不可能出现。

## 例子
```js
// eslint.config.js（产品代码目录）
rules: {
  'no-restricted-imports': ['error', {
    paths: [{
      name: 'react',
      importNames: ['useEffect', 'useLayoutEffect'],
      message:
        'useEffect is banned in product code. ' +
        'Derived state: compute during render. ' +
        'Subscriptions: use framework/useSubscription. ' +
        'Events: handle in the event handler.',
    }],
  }],
}
```
其他候选：手写 `setTimeout` 做时序协调、`any` 类型、裸 `fetch`（应统一走带重试和类型的 client）。

## 各家视角
### 来源：[[2026-11-11-lauren-tan-all-code-is-slop]]
在 GrokBot 中，`useEffect` 在产品代码里被禁用，只能在 Dune 框架的特定 API 内部使用。

## 相关的既有思想
背景补充：
- React 官方文档 *You Might Not Need an Effect*，列举了 effect 的大量误用场景。
- **Make illegal states unrepresentable**（Yaron Minsky）、**Pit of Success**（Rico Mariani）。

## 我的疑问
- 封装 API 本身也需要维护；禁掉的东西多了，会不会让人类开发者难以接受？

## 实验想法
- [ ] 在一个 React 项目中统计 `useEffect` 的数量，按 React 文档的分类给每处打标签（是否属于误用），估算误用率。
