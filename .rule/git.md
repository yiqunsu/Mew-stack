# Commit、PR、issue 规则（英文）

**何时读**：写 commit message、开 PR、写 issue 或评论之前。

commit、PR、issue 及其评论一律用英文；仓库内的知识内容仍用中文。

## Commit message 格式
```
Ingest Lauren Tan's talk on agent guardrails     ← 标题
                                                  ← 空行
Why this change: one or two sentences.            ← 正文：先写为什么

Group heading                                     ← 改动多时按类型分组
- What changed, as a bullet
```

### 标题
- 祈使语气：Add / Merge / Ingest / Fix，不用 Added / Adds。
- 首字母大写，结尾不加句号。
- 尽量不超过 50 个字符，最多 72。
- 检验方法：能接在 "If applied, this commit will ..." 后面读通。

### 正文
- 与标题之间空一行，每行不超过 72 个字符。
- 重点写**为什么改**和**改了什么**，不写怎么改（diff 里能看到）。
- 改动多时按类型分组，每组一个小标题加若干条目。
- 只有一处小改动时可以省略正文。
- 结尾附上当前会话要求的 `Co-Authored-By` 署名行。

## 原子提交
- 一个 commit 只做一件事。
- 摄入新来源、融合卡片、调整规则，能分开就分开提交。

## 用词
- 引用仓库内的文件和概念时，用英文文件名（如 `deterministic-guardrails`），不在英文里夹中文。

## 常用标题示例
- `Ingest <author>'s <talk/article> on <topic>`
- `Absorb <source> into <concept>`
- `Merge <old cards> into <new card>`
- `Add <rule/template/skill>`
- `Update <file> to <purpose>`

## PR 和 issue
- 标题遵循 commit 标题的规则。
- 正文写清三件事：背景（为什么）、改动（是什么）、需要 review 的地方。

## 参考
- Chris Beams, *How to Write a Git Commit Message*（七条规则）
- Conventional Commits：另一种以 `type(scope): subject` 为格式的流派，本仓库未采用。
