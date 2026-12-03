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
- 正文写清三件事：背景（为什么）、改动（是什么）、需要 review 的地方。PR 使用 `.github/pull_request_template.md`。
- issue 使用 `.github/ISSUE_TEMPLATE/` 中的模板：摄入请求（Ingest request）或想法（Idea）。

## 版本与更新日志
- 版本号遵循 `CHANGELOG.md` 开头定义的规则：MAJOR 为结构或规则的不兼容变化，MINOR 为新功能、新路径或一批新来源，PATCH 为修正和小幅补充。1.0 之前结构还在调整，不兼容的结构变化记为 MINOR；发布 1.0 表示结构稳定。
- 有值得记录的改动时，在 `CHANGELOG.md` 的 `[Unreleased]` 下用英文补一条，按 Added / Changed / Removed / Fixed 分组。
- 发布新版本时：把 `[Unreleased]` 改成版本号和日期，更新文末的比较链接，运行 `python3 scripts/mew.py build` 刷新版本徽章，提交后打 tag（如 `v0.4.0`）并创建 GitHub Release。发布需要用户同意。
- 提交前用 `python3 scripts/mew.py lint-commits origin/main..HEAD` 检查 message。

## 参考
- Chris Beams, *How to Write a Git Commit Message*（七条规则）
- Conventional Commits：另一种以 `type(scope): subject` 为格式的流派，本仓库未采用。
