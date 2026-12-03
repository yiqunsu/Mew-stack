---
title: Dashboard
---

> 在 Obsidian 中打开，并安装社区插件 **Dataview** 后，下面的查询会渲染成实时表格。在 GitHub 上只会显示查询代码；网站上不发布本页，静态列表见 [来源](sources/index.md) 和 [概念](concepts/index.md)。

## 待处理：候选卡

刚摄入、等待提炼或实验的概念卡。

```dataview
TABLE WITHOUT ID file.link AS "概念", aliases[0] AS "English", harness AS "Harness", length(sources) AS "来源数", updated AS "更新"
FROM "concepts"
WHERE status = "candidate"
SORT updated DESC
```

## 概念层：按状态统计

```dataview
TABLE WITHOUT ID status AS "状态", length(rows) AS "数量"
FROM "concepts"
GROUP BY status
```

## 吸收最多的概念

来源越多、融合的卡越多，说明这个概念越"上层"。

```dataview
TABLE WITHOUT ID file.link AS "概念", length(sources) AS "来源数", length(merged_from) AS "已融合", status AS "状态"
FROM "concepts"
SORT length(sources) DESC, length(merged_from) DESC
```

## 最近摄入的来源

```dataview
TABLE WITHOUT ID file.link AS "来源", author AS "作者", type AS "类型", harness AS "Harness", ingested AS "摄入日期"
FROM "sources"
SORT ingested DESC
LIMIT 10
```

## 进行中的实验

```dataview
TABLE WITHOUT ID file.link AS "实验", concepts AS "概念", status AS "状态", result AS "结果"
FROM "experiments"
WHERE file.name != "index"
SORT started DESC
```

## 尚未决定的讨论

```dataview
LIST
FROM "discussions"
WHERE status = "open"
```
