# 2025 CCF A/B 会议 Best Paper 收集

本目录用于整理 2025 年 CCF A/B 会议 Best Paper、Distinguished Paper、Outstanding Paper、Distinguished Artifact 等官方获奖论文信息，并尽量补齐公开 PDF 和代码/Artifact 链接。

## 文件结构

- `ccf_ab_2025_best_papers.csv`：对外使用的总追踪表，覆盖 `metadata/venues/ccf_a_b_conferences_2026.csv` 中的 190 个 CCF A/B 会议。
- `ccf_ab_2025_best_papers_master.csv`：工作总表，与 `ccf_ab_2025_best_papers.csv` 同步。
- `ccf_ab_2025_online_search_status.csv`：按会议统计逐项联网检索进度。
- `ccf_ab_2025_need_download_or_code.csv`：仍缺 PDF、代码/Artifact，或仍是 PC 端线索待复核的条目。
- `ccf_ab_2025_code_repos_metrics.csv`：代码仓指标表，记录 GitHub/GitLab 仓库的 stars、forks、open issues 及获取时间。
- `ccf_ab_2025_pdf_download_gaps_for_user.csv`：已确认获奖但本地没有 PDF 的清单，包含未下载原因归类和建议尝试入口。
- `collection_stats_current.md`：按 2026-06-04 当前主表重新生成的统计，优先看这个而不是旧统计。
- `ccf_ab_2025_reading_priority.csv`：按 CCF 等级、奖项类型、本地 PDF、代码/Artifact、领域相关性生成的阅读优先级清单。
- `ccf_ab_2025_remaining_gaps_current.csv`：按当前本地文件状态重新计算的缺口清单，包含待下载 PDF、待找代码、待复核和疑似错配。
- `ccf_ab_2025_excluded_or_mismatch.csv`：逐项联网检索后排除的错配线索。
- `pdfs/`：已下载 PDF。
- `sources/`：必要时保存官方来源页面、JSON 或辅助材料。
- `imports/pc_codex_2025/`：PC 端收集结果的原始快照，只作为线索，不直接视为最终确认。

## 状态含义

- `逐项联网已检索`：已经逐个打开官网、官方 awards/program/proceedings 页面或一手来源确认。
- `逐项联网已检索-待补PDF代码`：官方奖项已确认，但 PDF 或代码/Artifact 尚未逐条补齐。
- `逐项联网已检索-未下载`：官方奖项已确认，PDF 暂未下载，常见原因是 ACM/IEEE 受限或未找到开放版本。
- `PC端收集待复核`：来自 PC 端收集结果，只能作为线索，仍需逐项联网检索。
- `待逐项联网检索`：该会议尚未开始逐项打开网页检索。
- `代码仓Stars/Forks/OpenIssues`：来自 GitHub/GitLab API；GitHub 的 `open_issues_count` 使用平台 API 字段。

## 使用原则

优先采用会议官网、ACM/IEEE/USENIX/IACR/NDSS 官方页面、proceedings 前言或官方 awards 页面。博客、新闻稿、社交媒体只能作为线索，除非官网未公布细节且该页面来自作者或机构一手来源。

联网检索按会议逐项进行；本地脚本只用于整理 CSV、复制文件和校验 PDF，不用于批量查询网页。

## 收集口径

- CCF-A 会议采用较宽口径：可收 Best Paper、Best Student Paper、Distinguished Paper、Outstanding Paper、Honorable Mention、Artifact 等官方获奖论文。
- CCF-B 会议采用收窄口径：优先收 Best Paper、Best Student Paper 等核心最佳论文奖项；Distinguished、Honorable Mention、Artifact 等扩展奖项默认不大量纳入主统计，除非后续明确需要。
- 统计时区分“严格最佳论文”和“官方获奖论文”，避免把 CCS 这类 Distinguished Paper 数量较多的会议误读为拥有大量 Best Paper。
