# CCF A/B 最佳论文

[English version](README.en.md) | [可视化首页](site/index.html) | [2024](collections/2024/) | [2025](collections/2025/) | [2026](collections/2026/) | [会议元数据](metadata/venues/) | [维护工具](tools/collection/)

CCF A/B 会议最佳论文和相关获奖论文资料库。当前覆盖 2024-2026 年，整理题名、作者、奖项类型、PDF、代码/项目链接、核验状态和会议覆盖情况。

## 目前收录

| 年份 | 论文条目 | 覆盖会议 | 严格统计 | 本地 PDF | 代码/项目链接 | CCF 分布 |
|---|---:|---:|---:|---:|---:|---|
| 2024 | 128 | 59 | 101 | 113 | 76 | A 77 / B 51 |
| 2025 | 526 | 136 | 266 | 77 | 147 | A 343 / B 183 |
| 2026 | 24 | 5 | 19 | 21 | 14 | A 24 / B 0 |
| **合计** | **678** | **200 个会议-年份** | **386** | **211** | **237** | **A 444 / B 234** |

2026 年很多会议尚未公布获奖论文，所以当前数量较少。

## 直接入口

| 目标 | 文件 |
|---|---|
| 查看全部论文数据 | `collections/<year>/ccf_ab_<year>_best_papers_master.csv` |
| 浏览简版年度表 | `collections/<year>/ccf_ab_<year>_best_papers.csv` |
| 看阅读顺序 | `collections/<year>/ccf_ab_<year>_reading_priority.csv` |
| 找缺 PDF / 缺代码条目 | `collections/<year>/ccf_ab_<year>_remaining_gaps_current.csv` |
| 打开已下载 PDF | `collections/<year>/pdfs/` |
| 查看会议和期刊元数据 | `metadata/venues/` |
| 重新统计数量 | `tools/collection/summarize_best_papers.py` |

## 年度目录

| 目录 | 论文条目 | 覆盖会议 | 本地 PDF | 代码/项目链接 | 入口 |
|---|---:|---:|---:|---:|---|
| `collections/2024/` | 128 | 59 | 113 | 76 | [2024 README](collections/2024/) |
| `collections/2025/` | 526 | 136 | 77 | 147 | [2025 README](collections/2025/) |
| `collections/2026/` | 24 | 5 | 21 | 14 | [2026 README](collections/2026/) |

## 目录结构

```text
.
|-- collections/           # 2024-2026 年度论文表和 PDF
|-- metadata/venues/       # CCF 会议、期刊、投稿目标等元数据
|-- tools/collection/      # 统计脚本和维护记录
|-- roadmap/plans/         # 阅读、投稿和选题规划笔记
`-- site/                  # 静态首页
```

原始网页快照、导入中间文件和本地克隆的代码仓库不提交到 git。PDF 通过 Git LFS 管理。

```bash
git clone https://github.com/Jing-XING/best-paper-repo.git
cd best-paper-repo
git lfs pull
```
