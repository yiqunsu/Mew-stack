---
title: 确定性护栏
aliases: [Deterministic Guardrails, 纠正即检查, Corrections Become Checks, Nothing Left to Review, 禁用细微模式, Ban Nuanced Patterns, Categorical Elimination, 目录即上下文, Directory as Context, Architectural Boundaries, Dependency Boundaries, 报错信息即 prompt, Lint Errors as Prompts, Instructive Error Messages, 注释是逃生舱口, Comments as Escape Hatch, Ban Comments]
status: candidate
sources: ["[[2026-11-11-lauren-tan-all-code-is-slop]]"]
related: ["[[inverted-trust-pyramid]]", "[[codebase-as-agent-input]]", "[[verification-loop]]"]
merged_from: [corrections-become-checks, ban-nuanced-patterns, directory-as-context, lint-errors-as-prompts, comments-as-escape-hatch]
harness: [coding]
tags: [agentic-engineering, guardrails, lint, architecture, code-quality]
created: 2026-12-03
updated: 2026-12-03
---

*Deterministic Guardrails*

<!-- 概念卡是上层的概念层：它会不断吸收新来源、融合相近的卡，越长越丰满。只吸收，不评判；讨论放到 discussions/。 -->

## 一句话
用代码结构和自动检查来约束 agent，而不是靠文字规则：每一次纠正都变成一条必然会执行的检查，让一整类错误不再可能出现。

## 展开
这是 [[inverted-trust-pyramid|倒金字塔信任模型]] 第 1–2 层的具体做法，包含护栏怎么长出来、长成什么形态、怎么给 agent 反馈。

### 1. 护栏怎么长出来：纠正即检查（Corrections Become Checks）
- 每一次在 review 中纠正 agent，都把这次纠正变成一条确定性检查，或者通过 API/架构设计让这类错误不再可能出现，直到没有什么需要人来 review。
- 护栏不是事先设计好的，而是从真实的错误中一条条长出来。
- review 评论是一次性的，只对这一个 PR 生效；检查是永久的，对之后所有 PR 生效。
- 判断标准：同一类纠正第二次出现时，就固化成检查。

### 2. 形态一：禁用细微模式（Ban Nuanced Patterns）
- 如果一个 API 需要细致的判断力才能用对，就不指望 agent 用对：直接禁掉它，再提供一个只有一种正确用法的高层封装。
- "细微"指正确与错误的用法在语法上看起来一样，区别只在语义和上下文里，而这正是 agent 最不擅长的判断。
- 做法分两步：(1) 用 lint 规则在产品代码中禁用；(2) 在框架层提供受控的替代 API，原始 API 只允许出现在框架内部。
- 收益是 "categorically eliminated"：不是减少这类 bug，而是让这一整类 bug 不可能出现。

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

### 3. 形态二：目录即上下文（Directory as Context）
- 用目录结构表达"这段代码运行在哪里、可以依赖什么"，再用依赖图分析器把这些边界变成会让 CI 失败的硬约束。
- 目录名本身就是给 agent 的上下文：agent 打开 `electron-main/` 下的文件时，立刻知道这是主进程环境。
- 光有目录名还不够，agent 仍可能跨界 import，所以要把"禁止 A 依赖 B"变成确定性检查。这是一种**机器可执行的架构文档**，永远不会过时。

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

### 4. 反馈方式：报错信息即 prompt（Lint Errors as Prompts）
- lint 报错信息要写成给 agent 的修复指导：不只说"不许"，还要说清"该怎么做"。
- AGENTS.md 里的规则要和整个上下文争夺注意力，而且是在 agent 犯错**之前**说的；lint 报错出现在 agent **刚犯错的那一刻**，精确指向那一行，而且 agent 必须处理它才能通过检查。
- 报错信息的质量直接决定 agent 的修复质量：只写 "X is not allowed"，agent 往往会找最近的绕路方案；写明根本修复方法，它就会走正路。
- 写法要点：说明为什么禁止、给出替代 API、指向示例代码。

```js
// ❌ 只禁止
message: 'setTimeout is not allowed.'

// ✅ 指向根本修复
message:
  'Do not use timers to coordinate UI state. ' +
  'If you are waiting for an external model to update, ' +
  'subscribe via useExternalStore(). ' +
  'See docs/patterns/external-state.md.'
```

### 5. 堵住逃生舱口：注释（Comments as Escape Hatch）
- 在 agent 写代码的场景下，注释常常不是在解释代码，而是在为 hack 辩护。
- 注释的三个问题：
  1. **会过时**：代码改了，注释没改。
  2. **无法强制执行**：注释只是文字，没有检查会去执行它。
  3. **是逃生舱口**：agent 可以写一句"这里必须这样做，因为……"来合理化偷懒，`eslint-disable` 加理由注释就是典型。
- 此外，agent 被纠正后会过度矫正（over-rotate），文档和 rules 里的话也可能被它过度泛化。
- 做法：禁止绝大多数注释；需要表达的约束改用 lint 规则和类型来表达。

```ts
// agent 写出来的典型"辩护式注释"
// Use setTimeout to wait for the VS Code model to settle before React re-renders.
setTimeout(() => setValue(model.getValue()), 0);
```
问题的根源是命令式模型与声明式渲染的冲突，修复应在架构层（例如提供一个订阅式的桥接 API），而不是计时器补丁。

## 例子
一条护栏从出现到生效的完整过程：
1. review 时发现 agent 又用了 `any`
2. 不留评论，而是开启 `@typescript-eslint/no-explicit-any`，并写好指向修复方法的报错信息
3. 让 agent 修复全仓库的现有违规
4. 从此这类评论再也不需要了

## 各家视角
### 来源：[[2026-11-11-lauren-tan-all-code-is-slop|All Code Is Slop (Except Mine)]]
- 每一次纠正都要变成确定性检查，或者通过 API/架构设计消除，直到"nothing left to review"。她的这套环境是在约六个月里逐步搭起来的。
- 在 GrokBot 中，`useEffect` 在产品代码里被禁用，只能在 Dune 框架的特定 API 内部使用。
- GrokBot 中有 `electron-vendor`、`electron-main` 等顶层目录，用依赖图分析器禁止它们互相 import，防止主线程代码在渲染端造成卡顿。她提到在 Cursor 中见过这种反模式。
- lint 规则的报错信息要指向根本修复，而不是让 agent 自己找绕路。
- agent 曾用 `setTimeout`、`requestAnimationFrame`、`requestIdleCallback` 打补丁，造成 GC 压力和卡顿，还写注释辩护。他们禁止了约 99% 的注释。

## 相关的既有思想
背景补充：
- **Make illegal states unrepresentable**（Yaron Minsky）、**Pit of Success**（Rico Mariani）：让错误的写法写不出来，让正确的写法最省力。
- React 官方文档 *You Might Not Need an Effect*，列举了 effect 的大量误用场景。
- **Clean Architecture / Hexagonal Architecture** 的依赖规则（内层不依赖外层）；**ArchUnit**（Java）用测试来断言架构约束。
- Elm 和 Rust 编译器以"友好且有指导性的报错"闻名。
- Robert C. Martin《Clean Code》把注释视为代码表达不足的补偿；John Ousterhout《A Philosophy of Software Design》强调注释在描述接口和设计意图上的价值，是另一种取向。
- **事后复盘（Postmortem）中的 action item**：不只修复这次事故，还要防止同类事故再发生。
- **Jidoka（自働化）**：丰田生产方式中出现异常就停线并根除原因。

## 实验想法
- [ ] 接下来两周，把每一条给 agent 的 review 纠正记录到一个文件里，并标注"可固化 / 不可固化"；周末把可固化的全部做成检查。
- [ ] 在一个 React 项目中统计 `useEffect` 的数量，按 React 文档的分类给每处打标签，估算误用率。
- [ ] 给一个现有项目加上 dependency-cruiser，先只写 1–2 条规则，看看已有多少违规。
- [ ] 对同一条 lint 规则，分别用"只禁止"和"指向修复"两种报错信息，各让 agent 修 5 次同类违规，对比修复质量。
- [ ] 在 agent 最近生成的 20 个 PR 中统计注释，把每条注释分类为"解释意图 / 辩护 hack / 重复代码"，看看比例。
