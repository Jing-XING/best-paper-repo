# CCF A/B 最佳论文观测库

[English version](README.en.md) | [可视化首页](site/index.html) | [2024](collections/2024/) | [2025](collections/2025/) | [2026](collections/2026/) | [会议元数据](metadata/venues/) | [工具](tools/collection/)

这是一个面向选题、追踪和快速阅读的 CCF A/B 会议获奖论文资料库，覆盖 2024-2026 年。它不是简单堆放 CSV 和 PDF，而是把“哪些会议已经公布奖项、哪些论文值得优先阅读、PDF 和代码是否可用、证据是否可靠”放在同一个可审计的数据包里。

## 当前概览

| 年份 | 条目数 | 去重题名 | 严格最佳/杰出论文 | PDF 链接 | 本地 PDF | 代码/项目链接 | 覆盖会议 | CCF 分布 |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| 2024 | 128 | 128 | 101 | 123 | 113 | 76 | 59 | A 77 / B 51 |
| 2025 | 526 | 516 | 266 | 333 | 77 | 147 | 136 | A 343 / B 183 |
| 2026 | 24 | 24 | 19 | 22 | 21 | 14 | 5 | A 24 / B 0 |
| **合计** | **678** | **668** | **386** | **478** | **211** | **237** | **200 个会议-年份** | **A 444 / B 234** |

2026 年覆盖量较少是正常状态：很多 2026 年会议尚未召开，或尚未公布获奖论文。上表的“去重题名”是逐年去重后相加，不是跨年份全局去重。

## 从这里开始

| 你想找什么 | 打开这里 |
|---|---|
| 某一年的完整主表 | `collections/<year>/ccf_ab_<year>_best_papers_master.csv` |
| 更适合公开浏览的清洁表 | `collections/<year>/ccf_ab_<year>_best_papers.csv` |
| 优先阅读队列 | `collections/<year>/ccf_ab_<year>_reading_priority.csv` |
| 缺 PDF / 缺代码的工作清单 | `collections/<year>/pdf_code_remaining_current.csv` 或 `ccf_ab_<year>_remaining_gaps_current.csv` |
| 已下载论文 PDF | `collections/<year>/pdfs/` |
| CCF 会议与期刊元数据 | `metadata/venues/` |
| 统计脚本和收集记录 | `tools/collection/` |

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

## 收集标准

数据表会区分“宽口径官方获奖论文”和“严格最佳论文阅读信号”，避免把阅读队列冲淡。

| 范围 | 规则 |
|---|---|
| CCF-A | 宽口径官方奖项：Best Paper、Best Student Paper、Outstanding、Distinguished、Honorable Mention、Artifact 及等价官方奖项都可以收集。 |
| CCF-B | 更窄的阅读口径：优先 Best Paper、Best Student Paper、Outstanding Paper。Honorable/Artifact/Distinguished 不批量纳入，除非确实有选题价值。 |
| 严格统计 | 排除 honorable mention、artifact-only、community-style awards；保留 Best Paper、Best Student Paper、Outstanding Paper、Marr Prize 等强阅读信号。 |
| 证据标准 | 搜索摘要不算证据。优先使用会议官方奖项页/日程页/论文集、出版商页面、OpenReview、ACL Anthology、USENIX、ACM、IEEE、作者或机构一手页面。 |

## 重新生成统计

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
