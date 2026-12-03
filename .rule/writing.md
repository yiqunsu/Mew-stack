# 写作与格式规则

**何时读**：在仓库里新建或编辑任何 Markdown 文件时。

## 语言
- 仓库内的知识内容用中文。commit、PR、issue 用英文，见 [git.md](git.md)。
- 技术术语保留英文原文，首次出现时写成「中文（English）」。

## 链接
- 纯 Markdown，内部链接统一用 Obsidian 双链 `[[文件名不带扩展名]]`。
- 正文里的双链**必须带显示文字**：`[[文件名|中文名]]`，在表格里写成 `[[文件名\|中文名]]`，让读者看到标题而不是文件名。frontmatter 里的 `sources`、`related` 可以只写 `[[文件名]]`。
- 正文不写一级标题 `# ...`：页面标题来自 frontmatter 的 `title`。概念卡在正文开头用斜体写英文名，例如 `*Inverted Trust Pyramid*`。

## 文件命名
文件名一律用小写英文 kebab-case：
- sources：`YYYY-MM-DD-作者-短标题.md`，日期取演讲或发表日期，例如 `2026-11-11-lauren-tan-all-code-is-slop.md`。
- concepts：`概念英文名.md`，例如 `inverted-trust-pyramid.md`。名字应是上层概念，而不是某个具体技巧。
- experiments：`YYYY-MM-DD-短标题.md`。
- discussions：`短主题.md`，例如 `how-much-to-comment.md`。

## Frontmatter
- 每个文件都要有 frontmatter，字段以 `vault/templates/` 中对应的模板为准：`source.md`、`concept.md`、`principle.md`、`experiment.md`、`discussion.md`。
- 修改已有文件时，同步更新 `updated` 日期（如果模板有这个字段）。
