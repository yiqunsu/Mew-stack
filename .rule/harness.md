# Harness 路径规则

**何时读**：摄入新来源、新建概念卡，或需要填写 `harness` 字段时。

## 什么是 harness
这里的 harness 是广义的：包裹在模型外面的一切东西，包括上下文、工具、护栏、验证、记忆、编排等。不同的 harness 走不同的路径，每条路径是 Mew-stack 的一种"基因"。

## 填写 `harness` 字段
- 每个 source 和 concept 的 frontmatter 都要填 `harness` 字段。
- 取值必须是 `vault/harness/` 下已有路径页的文件名，例如 `[coding]`。
- 概念卡可以属于多条路径。跨路径通用的概念写 `general`，但标为 `general` 需要用户决定。

## 来源的 Harness 定位
source 笔记中的「Harness 定位」一节要写两件事：
1. 属于哪条路径。
2. 在这条路径上走的是什么方向，例如 coding 路径里的"走向软件工厂"。

## 新增路径
- 遇到不属于任何已有路径的来源时，**不要自行新增路径**，`harness` 字段暂时留空。
- 在汇报中提议新路径：名称（小写英文，如 `research`）和一句话定义。
- 用户确认后，参照 `vault/harness/coding.md` 新建 `vault/harness/路径名.md`：frontmatter 写 `title`（`路径名：中文名`）、`summary`（一句话）和 `tags: [harness]`，正文包含人工维护的「## 谱系」和自动生成的 `cards` 区块。`mew check` 从这些文件名读取合法的路径。然后在 `README.md` 的基因表中加一行，回填 `harness` 字段并运行 `python3 scripts/mew.py build`。
