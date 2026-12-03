# 工具规则：mew CLI

**何时读**：改完任何内容之后、提交之前，或者 CI 检查失败时。

`scripts/mew.py` 把本仓库的规则变成自动检查。只用 Python 标准库（3.9+），不需要安装依赖。

## 命令

| 命令 | 作用 | 何时运行 |
|---|---|---|
| `python3 scripts/mew.py build` | 重新生成自动区块：网站首页仪表盘（`vault/index.md`）、来源表和概念表（`vault/sources/index.md`、`vault/concepts/index.md`）、路径总览和各路径页的内容列表（`vault/harness/`）、README.md 的徽章和知识快照 | 新增或修改了 source、concept、harness 页或 CHANGELOG 之后 |
| `python3 scripts/mew.py check` | 检查 frontmatter、harness 取值、双链、融合残留、各路径页「谱系」是否完整、自动区块是否最新 | `build` 之后、提交之前 |
| `python3 scripts/mew.py lint-commits <range>` | 按 [git.md](git.md) 检查一段提交的 message | 推送之前，例如 `origin/main..HEAD` |
| `python3 scripts/mew.py lint-msg <file>` | 检查单条 commit message | 由 commit-msg hook 调用 |

标准流程：改内容 → `build` → `check` → 提交。

## 自动区块
- 文件中 `<!-- mew:名称:start -->` 和 `<!-- mew:名称:end -->` 之间的内容由 `build` 生成，**不要手改**，改了也会被覆盖，`check` 也会报错。
- 各路径页（`vault/harness/<路径>.md`）的「## 谱系」一节**不是**自动区块，由人工维护：路径下的每个来源和概念卡都必须出现在这一节，`check` 会检查这一点。
- 成熟度（路径总览和首页）：概念卡 `candidate` 记 0、`tested` 记 1、`evergreen` 记 2，取平均后除以 2，不计 `rejected` 的卡。

## 报错处理
- 每条报错都写明了修复方法，照做即可。
- 不要为了让检查通过而绕过规则，例如删掉必填字段、把链接改成纯文本。确实需要调整规则时，先向用户提议。

## CI 与本地 hooks
- 每次推送到 `main` 和每个 PR 都会在 GitHub Actions 中运行 `check` 和 `lint-commits`（`.github/workflows/check.yml`）。
- 运行 `sh scripts/install-hooks.sh` 可以在本地安装同样的检查：提交前运行 `check`，写完 commit message 后运行 `lint-msg`。

## 网站
- 网站用 [Quartz](https://quartz.jzhao.xyz) 从 `vault/` 生成，每次推送到 `main` 由 `.github/workflows/deploy.yml` 构建并发布到 GitHub Pages：https://yiqunsu.github.io/Mew-stack/
- 站点设置在根目录的 `quartz.config.yaml`（只写和 Quartz 默认值不同的部分），样式在 `quartz/styles/custom.scss`，图标在 `quartz/static/`。
- `vault/templates/`、`vault/dashboard.md` 不发布，见 `quartz.config.yaml` 的 `ignorePatterns`。
- 首页仪表盘的 HTML 由 `mew build` 生成，样式类名以 `mew-` 开头，改样式时两边要对应。

## 修改 mew 本身
- 新增一条规则时，优先考虑能否在 `mew.py` 里写成检查，而不只是写进文档。
- 报错信息要写明怎么修复，并指向对应的 `.rule/` 文件。
