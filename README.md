# CCF A/B 最佳论文观测库

[English version](README.en.md) | [可视化首页](site/index.html) | [2024](collections/2024/) | [2025](collections/2025/) | [2026](collections/2026/) | [会议元数据](metadata/venues/) | [维护工具](tools/collection/)

这是一个面向 **研究选题、论文精读、方向扫描和资料归档** 的 CCF A/B 会议获奖论文资料库，当前覆盖 2024-2026 年。它关注的不只是“论文题名列表”，而是围绕一篇获奖论文真正可用的上下文来整理：奖项是否已经公布，题名和作者是否核验，PDF 是否可读，代码或项目页是否存在，会议覆盖是否充分，以及哪些论文更适合优先进入阅读队列。

这个仓库适合几类场景：

- **快速判断近年热点方向**：按 CCF A/B 会议、年份和奖项类型浏览获奖论文，形成对系统、AI、数据库、网络、安全、HCI、理论等方向的横向感知。
- **做选题和开题前的材料池**：从严格最佳/杰出论文中抽取高价值题目，结合代码、PDF 和会议信息判断可复现性与延展空间。
- **搭建阅读清单**：用 `reading_priority` 和严格统计口径，把“官方获奖很多”与“最值得先读”分开。
- **核对 PDF 与代码资源**：集中查看哪些论文已有本地 PDF、哪些只找到公开链接、哪些还缺代码或 Artifact。
- **维护可审计的数据集**：每一行保留核验状态、证据来源、PDF 状态和代码状态，方便后续继续补齐，而不是依赖一次性搜索结果。

## 当前概览

| 年份 | 条目数 | 去重题名 | 严格最佳/杰出论文 | PDF 链接 | 本地 PDF | 代码/项目链接 | 覆盖会议 | CCF 分布 |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| 2024 | 128 | 128 | 101 | 123 | 113 | 76 | 59 | A 77 / B 51 |
| 2025 | 526 | 516 | 266 | 333 | 77 | 147 | 136 | A 343 / B 183 |
| 2026 | 24 | 24 | 19 | 22 | 21 | 14 | 5 | A 24 / B 0 |
| **合计** | **678** | **668** | **386** | **478** | **211** | **237** | **200 个会议-年份** | **A 444 / B 234** |

2026 年覆盖量较少是正常状态：不少会议尚未召开，或尚未公布获奖论文。上表的“去重题名”是逐年去重后相加，不是跨年份全局去重。

## 如何使用

| 目标 | 建议入口 |
|---|---|
| 查看某一年完整数据 | `collections/<year>/ccf_ab_<year>_best_papers_master.csv` |
| 给他人分享更干净的年度表 | `collections/<year>/ccf_ab_<year>_best_papers.csv` |
| 挑选优先阅读论文 | `collections/<year>/ccf_ab_<year>_reading_priority.csv` |
| 继续补 PDF 或代码 | `collections/<year>/pdf_code_remaining_current.csv` 或 `ccf_ab_<year>_remaining_gaps_current.csv` |
| 直接打开已下载论文 | `collections/<year>/pdfs/` |
| 查 CCF 会议、期刊和投稿目标 | `metadata/venues/` |
| 复算统计或检查维护记录 | `tools/collection/` |

## 数据口径

本仓库把“官方获奖论文集合”和“优先精读信号”分开处理。这样既能保留会议官方奖项的完整性，也能避免阅读清单被 Honorable Mention、Artifact、Community Award 等扩展奖项稀释。

| 范围 | 规则 |
|---|---|
| CCF-A | 宽口径官方奖项：Best Paper、Best Student Paper、Outstanding、Distinguished、Honorable Mention、Artifact 及等价官方奖项都可以收集。 |
| CCF-B | 更窄的阅读口径：优先 Best Paper、Best Student Paper、Outstanding Paper。Honorable/Artifact/Distinguished 不批量纳入，除非确实有选题价值。 |
| 严格统计 | 排除 honorable mention、artifact-only、community-style awards；保留 Best Paper、Best Student Paper、Outstanding Paper、Marr Prize 等强阅读信号。 |
| 证据标准 | 搜索摘要不算证据。优先使用会议官方奖项页、会议日程、论文集、出版商页面、OpenReview、ACL Anthology、USENIX、ACM、IEEE、作者或机构一手页面。 |
| 代码状态 | 只把明确关联到论文的 GitHub、项目页、Artifact 或上游实现入口计入代码/项目链接；泛泛的搜索结果不计入。 |

## 目录结构

```text
.
|-- collections/
|   |-- 2024/              # 2024 年获奖论文、PDF、阅读优先级、缺口清单
|   |-- 2025/              # 当前最大的年度集合，包含 PDF/代码状态与统计
|   `-- 2026/              # 早期已确认奖项和后续追踪框架
|-- metadata/
|   |-- venues/            # CCF A/B 会议、期刊与投稿目标元数据
|   `-- reference/         # 选题和标题评审相关参考材料
|-- tools/
|   `-- collection/        # 统计脚本、人工检索批次和审计记录
|-- roadmap/
|   `-- plans/             # 阅读、投稿和选题规划笔记
`-- site/
    `-- index.html         # 中文可视化首页，可用于 GitHub Pages 或本地预览
```

原始网页快照、导入中间文件、浏览器下载残留和本地克隆的代码仓库不会提交到 git。代码可用性以 CSV 中的仓库/项目 URL 为准；源文件包另行打包用于云盘保存。

## 维护与复算

统计表由一个小型 CSV 脚本生成，便于在补充 PDF、代码或新会议后复算：

```bash
python3 tools/collection/summarize_best_papers.py collections/2024/ccf_ab_2024_best_papers_master.csv
python3 tools/collection/summarize_best_papers.py collections/2025/ccf_ab_2025_best_papers_master.csv
python3 tools/collection/summarize_best_papers.py collections/2026/ccf_ab_2026_best_papers_master.csv
```

PDF 和其他二进制研究材料通过 Git LFS 管理：

```bash
git clone https://github.com/Jing-XING/best-paper-repo.git
cd best-paper-repo
git lfs pull
```
