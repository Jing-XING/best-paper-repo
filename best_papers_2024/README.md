# 2024 CCF A/B Best Paper 追踪

本目录用于按 2025 Best Paper 库的同一标准，整理 2024 年 CCF A/B 会议官方获奖论文。

## 文件

- `ccf_ab_2024_best_papers_master.csv`：2024 年已收集主表，当前条目均已达到官方页、官方日程/论文集、ACM/IEEE/USENIX 等官方汇总或作者/机构一手来源核验。
- `ccf_ab_2024_best_papers.csv`：对外同步表，当前与主表一致。
- `ccf_ab_2024_best_papers_tracking.csv`：覆盖 190 个 CCF A/B 会议的 2024 Best Paper 追踪骨架。
- `target_conferences_2024_best_papers_tracking.csv`：当前投稿计划重点会议的 2024 Best Paper 追踪骨架：ICNP、CIKM、EMNLP、Middleware、ICDM、SoCC。
- `collection_stats_current.md`：当前数量、严格口径、PDF/代码和会议覆盖统计。
- `ccf_ab_2024_remaining_gaps_current.csv`：尚未形成已核验获奖论文条目的会议缺口。
- `ccf_ab_2024_reading_priority.csv`：按目标会议、CCF 等级、严格口径、PDF/代码可用性排序的阅读优先级。

## 收集口径

- CCF-A 会议采用宽口径：Best Paper、Best Student Paper、Distinguished Paper、Outstanding Paper、Honorable Mention、Artifact 等官方获奖论文都可收。
- CCF-B 会议采用收窄口径：优先 Best Paper、Best Student Paper、Outstanding Paper 等核心最佳论文；Distinguished、Honorable Mention、Artifact 默认不大量纳入主统计，除非明确需要。
- 统计时必须区分“严格最佳论文”和“宽口径官方获奖论文”。

## 执行规则

1. 优先查会议官网 awards/program/proceedings 页面。
2. 其次查官方出版入口、OpenReview、ACL Anthology、USENIX/ACM/IEEE/IACR/NDSS 页面。
3. 再查作者主页、机构新闻、项目页、GitHub/GitLab/Zenodo/OSF。
4. 搜索摘要、二手博客、社媒只能作为线索，不能直接作为已确认结论。
5. PDF 下载后填写 `本地PDF`，代码/Artifact 链接写入 `代码仓库`。

## 关键词字段

两张追踪表都显式保留：

- `奖项搜索关键词`
- `论文PDF搜索关键词`
- `代码搜索关键词`
