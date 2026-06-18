# 2026 CCF A/B Best Paper 追踪

本目录用于追踪 2026 年 CCF A/B 会议官方获奖论文。当前日期为 2026-06-05，很多 2026 会议尚未召开或尚未公布 awards，因此本目录先建立追踪骨架和搜索关键词，不把未核验信息写成结论。

## 文件

- `ccf_ab_2026_best_papers_master.csv`：截至当前日期已可官方核验的 2026 获奖论文主表。
- `ccf_ab_2026_best_papers.csv`：对外同步表，当前与主表一致。
- `ccf_ab_2026_best_papers_tracking.csv`：覆盖 190 个 CCF A/B 会议的 2026 Best Paper 追踪表。
- `target_conferences_2026_best_papers_tracking.csv`：仅包含当前投稿计划重点会议：ICNP、CIKM、EMNLP、Middleware、ICDM、SoCC。
- `collection_stats_current.md`：当前数量、严格口径、PDF/代码和会议覆盖统计。
- `ccf_ab_2026_remaining_gaps_current.csv`：尚未形成已核验获奖论文条目的会议缺口；多数 2026 下半年会议属于未公布。
- `ccf_ab_2026_reading_priority.csv`：按目标会议、CCF 等级、严格口径、PDF/代码可用性排序的阅读优先级。

## 字段说明

- `奖项搜索关键词`：用于找官方 awards/program/proceedings 页面。
- `论文PDF搜索关键词`：用于找论文 PDF、arXiv、OpenReview、ACL Anthology、USENIX/ACM/IEEE 页面。
- `代码搜索关键词`：用于找 GitHub/GitLab/Zenodo/OSF/Artifact 页面。
- `奖项公布状态`：在未联网核验或未公布前，不得写成已确认。
- `核验状态`：只有打开官网、官方 proceedings、官方 awards 页面或一手来源后，才能从“待逐项联网检索”改为已核验状态。

## 收集口径

- CCF-A 会议采用宽口径：Best Paper、Best Student Paper、Distinguished Paper、Outstanding Paper、Honorable Mention、Artifact 等官方获奖论文都可收。
- CCF-B 会议采用收窄口径：优先 Best Paper、Best Student Paper、Outstanding Paper 等核心最佳论文；Distinguished、Honorable Mention、Artifact 默认不大量纳入主统计，除非明确需要。
- 统计时必须区分“严格最佳论文”和“宽口径官方获奖论文”。

## 2026 执行规则

1. 先查会议官网 awards/program/proceedings 页面。
2. 未公布时，只记录 `待联网核验/未到稳定公布期`，不要根据搜索摘要补题名。
3. 公布后补 `奖项类型`、`论文题名`、`作者`、`官方奖项来源`。
4. 再找 PDF 和代码/Artifact，优先使用官方开放页面、作者主页、arXiv/OpenReview/ACL Anthology/USENIX/ACM/IEEE 页面。
5. 下载 PDF 后填 `本地PDF`，并更新 `下载状态`。
6. 代码仓指标只对 GitHub/GitLab 等可取指标平台记录 stars/forks/issues；项目页、Zenodo、OSF 只记录来源，不强行填指标。
