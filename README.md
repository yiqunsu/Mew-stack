<p align="center">
  <img src="assets/banner.svg" alt="Mew-stack" width="100%">
</p>

<p align="center">
  <b>一个由 agent 维护、由人做决策的 Agent Harness 知识库</b><br>
  <sub>An agent-maintained, human-curated knowledge base of agent harness methodologies.</sub>
</p>

<!-- 徽章由 `python3 scripts/mew.py build` 自动生成，请勿手改。 -->
<!-- mew:badges:start -->
<p align="center">
<img alt="version" src="https://img.shields.io/badge/version-0.4.0-ff8fb1">
<img alt="sources" src="https://img.shields.io/badge/sources-1-b48ead">
<img alt="concepts" src="https://img.shields.io/badge/concepts-6-b48ead">
<img alt="harness paths" src="https://img.shields.io/badge/harness_paths-2-b48ead">
<a href="https://github.com/yiqunsu/Mew-stack/actions/workflows/check.yml"><img alt="check" src="https://github.com/yiqunsu/Mew-stack/actions/workflows/check.yml/badge.svg"></a>
<a href="LICENSE"><img alt="license" src="https://img.shields.io/badge/license-CC_BY_4.0-6c757d"></a>
<img alt="last commit" src="https://img.shields.io/github/last-commit/yiqunsu/Mew-stack?color=6c757d">
</p>
<!-- mew:badges:end -->

<p align="center">
  <a href="https://yiqunsu.github.io/Mew-stack/"><b>在线阅读</b></a> ·
  <a href="#快速开始">快速开始</a> ·
  <a href="#架构">架构</a> ·
  <a href="#知识快照">知识快照</a> ·
  <a href="#路线图">路线图</a> ·
  <a href="CHANGELOG.md">更新日志</a>
</p>

---

## 目录

- [这是什么](#这是什么)
- [名字的由来](#名字的由来)
- [什么是 Harness](#什么是-harness)
- [架构](#架构)
- [工作流](#工作流)
- [快速开始](#快速开始)
- [知识快照](#知识快照)
- [项目结构](#项目结构)
- [路线图](#路线图)
- [许可证](#许可证)

## 这是什么

Mew-stack 从各路高手那里吸收 Agent Harness 方法论，整理成一个**不断生长的概念层**，经过实践验证后，最终沉淀成**可执行的** skills、规则和模板。

- **agent 负责维护**：摄入来源、整理概念卡、生成索引、运行检查。
- **人负责决策**：哪些概念值得实验、哪些原则值得采纳、卡片如何融合。
- **规则会自动执行**：仓库的约定写成了检查脚本，每次提交都会在 CI 中运行。

## 名字的由来

梦幻（Mew）是宝可梦的先祖，体内带有所有宝可梦的基因。Mew-stack 想做同样的事：**摄取一切有价值的 Agent Harness 方法论**，最终融合成一套属于自己的框架（stack）。

## 什么是 Harness

这里的 **Harness** 取广义：包裹在模型外面、决定它能做什么、怎么做、做得好不好的一切东西，包括上下文与提示、工具、约束与护栏、验证手段、记忆、编排方式等。

不同的 harness 走不同的路径。每一条路径就是 Mew 身上的一种"基因"，完整的谱系见[网站上的 Harness 谱系](https://yiqunsu.github.io/Mew-stack/harness/)。

| 基因（harness 路径） | 关注的问题 |
|---|---|
| `coding`：软件工程 harness | 如何让 agent 写出可信的代码，并逐步走向软件工厂 |
| ……（随着摄入不断新增） | |

## 架构

知识按约束力从弱到强分为四层，都放在 `vault/` 里。只停在概念层的知识是"听说过"，进入可执行层才算"拥有"。

```mermaid
flowchart LR
    S["④ 来源<br/>sources/<br/>原作者说了什么"] --> C["③ 概念层<br/>concepts/<br/>不断吸收、融合"]
    C --> P["② 个人原则<br/>principles/<br/>我的判断与取舍"]
    P --> X["① 可执行资产<br/>stack/<br/>skills · 规则 · 模板"]
    C -. 讨论不同取向 .-> D["discussions/"]
    C -. 在真实项目里验证 .-> E["experiments/"]
    E -. 证据 .-> P
```

**吸收，不评判**：很多方法论没有绝对的对错。来源和概念层只如实记录各家的说法；讨论和取舍放在 `discussions/`。

## 工作流

```mermaid
flowchart LR
    A["捕获<br/>/ingest 链接"] --> B["提炼<br/>读卡、改写、融合"]
    B --> V["验证<br/>做实验"]
    V --> F["固化<br/>原则 → stack/"]
    A -.-> K["mew build / check<br/>自动生成索引并检查"]
```

| 阶段 | 做什么 | 卡片状态 |
|---|---|---|
| 捕获 | `/ingest <链接>` 生成来源笔记，把概念优先吸收进已有的卡 | `candidate` |
| 提炼 | 用自己的话改写；相近的卡由 agent 提议融合，人确认 | `candidate` |
| 验证 | 在真实项目里做实验，记录到 `experiments/` | `tested` |
| 固化 | 结论写进 `principles/`，能自动化的做成 `stack/` 里的资产 | `evergreen` |

任何阶段的卡片都可能被标为 `rejected`，即"在我这里不适用"，并写明原因。

## 快速开始

**需要的工具**

- [Claude Code](https://claude.com/claude-code)：运行 `/ingest` 等 skill
- Python 3.9+：运行 `scripts/mew.py`，只用标准库，不需要安装依赖
- [Obsidian](https://obsidian.md/)（可选）：打开 `vault/` 文件夹，浏览双链和图谱；安装 Dataview 插件后可以使用 `vault/dashboard.md`

**摄入第一份素材**

```bash
git clone https://github.com/yiqunsu/Mew-stack.git
```

```bash
cd Mew-stack && claude
```

在 Claude Code 里输入：

```text
/ingest https://example.com/some-talk-or-article
```

**生成索引并检查**

```bash
python3 scripts/mew.py build
```

```bash
python3 scripts/mew.py check
```

**安装本地 git hooks（可选）**：提交前自动检查内容和 commit message。

```bash
sh scripts/install-hooks.sh
```

**随手收藏**：在手机上看到好文章时，用 [Ingest request](../../issues/new?template=ingest-request.yml) 模板开一个 issue，之后让 agent 批量摄入。

## 知识快照

<!-- 下方内容由 `python3 scripts/mew.py build` 自动生成，请勿手改。 -->
<!-- mew:snapshot:start -->
| Harness 路径 | 来源 | 概念 |
|---|---|---|
| [`coding`](vault/harness/coding.md) | 1 | 6 |
| [`general`](vault/harness/general.md) | 0 | 0 |

概念卡状态：`candidate` 6 · `tested` 0 · `evergreen` 0 · `rejected` 0
<!-- mew:snapshot:end -->

完整的列表见[网站](https://yiqunsu.github.io/Mew-stack/)，或仓库里的 [来源](vault/sources/index.md) 和 [概念](vault/concepts/index.md)。

## 项目结构

```text
Mew-stack/
├── vault/              全部知识：Obsidian 打开这里，网站只发布这里
│   ├── index.md        网站首页与知识仪表盘（自动生成）
│   ├── harness/        各条 harness 路径的主页（谱系由人维护）
│   ├── sources/        来源笔记：一个演讲或文章一份
│   ├── concepts/       概念层：不断吸收和融合的上层概念卡
│   ├── principles/     个人原则：只由人撰写
│   ├── experiments/    实验记录
│   ├── discussions/    不同取向的讨论与选择
│   ├── stack/          可执行资产：skills、lint 规则、项目模板
│   ├── templates/      各类笔记的模板（不发布）
│   └── dashboard.md    Obsidian 仪表盘，需要 Dataview 插件（不发布）
├── quartz/             网站的样式和图标（Quartz）
├── quartz.config.yaml  网站配置
├── scripts/            mew CLI 与 git hooks
├── assets/             图片资源
├── CLAUDE.md           agent 的红线与规则地图
├── .rule/              各项规则的详细说明，agent 按需阅读
└── .claude/skills/     知识库自身的 skills，例如 /ingest
```

## 路线图

- [x] **v0.1**：知识金字塔、`/ingest`、第一份来源
- [x] **v0.2**：README、更新日志、版本发布、issue 与 PR 模板
- [x] **v0.3**：`mew` CLI、CI 检查、自动生成索引、Obsidian 仪表盘
- [x] **v0.4**：用 Quartz 发布可浏览的网站，知识全部移入 `vault/`
- [ ] **以后**：有真实需求时，再考虑可操作的界面

## 许可证

内容和代码分开授权：

- **笔记内容**（`vault/` 里的全部 Markdown 文件）采用 [CC BY 4.0](LICENSE)：可以自由引用、转载和改编，注明出处即可。
- **代码**（`scripts/` 下的 mew CLI 与 git hooks）采用 [MIT](scripts/LICENSE)。

来源笔记中引用的原文、演讲内容等，版权归原作者所有，不在上述授权范围内。
