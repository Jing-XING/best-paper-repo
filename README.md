# CCF A/B Best Paper Observatory

一个面向选题、追踪和快速阅读的 CCF A/B 会议获奖论文资料库，覆盖 2024-2026 年。仓库目标不是简单堆 CSV 和 PDF，而是把“哪些会议已经公布、哪些论文值得优先读、PDF 和代码是否可用、收集证据是否可靠”放在同一个可审计的数据包里。

[Open the visual index](site/index.html) | [2024](collections/2024/) | [2025](collections/2025/) | [2026](collections/2026/) | [Venues](metadata/venues/) | [Tools](tools/collection/)

## Snapshot

| Year | Entries | Unique titles | Strict best/outstanding | PDF links | Local PDFs | Code/project links | Covered venues | CCF mix |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| 2024 | 128 | 128 | 101 | 123 | 113 | 76 | 59 | A 77 / B 51 |
| 2025 | 526 | 516 | 266 | 333 | 77 | 147 | 136 | A 343 / B 183 |
| 2026 | 24 | 24 | 19 | 22 | 21 | 14 | 5 | A 24 / B 0 |
| **Total** | **678** | **668** | **386** | **478** | **211** | **237** | **200 conference-years** | **A 444 / B 234** |

2026 coverage is intentionally sparse because many 2026 conferences have not happened or have not announced awards yet. The total unique-title count is a per-year sum, not a global cross-year deduplication.

## Start Here

| Need | Open this |
|---|---|
| Complete paper table for a year | `collections/<year>/ccf_ab_<year>_best_papers_master.csv` |
| Clean public table | `collections/<year>/ccf_ab_<year>_best_papers.csv` |
| Reading queue | `collections/<year>/ccf_ab_<year>_reading_priority.csv` |
| Missing PDF / code worklist | `collections/<year>/pdf_code_remaining_current.csv` or `ccf_ab_<year>_remaining_gaps_current.csv` |
| Downloaded papers | `collections/<year>/pdfs/` |
| Venue metadata | `metadata/venues/` |
| Collection scripts and audit notes | `tools/collection/` |

## Repository Map

```text
.
|-- collections/
|   |-- 2024/              # confirmed 2024 awards, PDFs, reading priority, gaps
|   |-- 2025/              # largest working collection, PDF/code status, metrics
|   `-- 2026/              # early confirmed awards plus tracking skeleton
|-- metadata/
|   |-- venues/            # CCF A/B venue lists and journal/conference metadata
|   `-- reference/         # supporting review/reference notes
|-- tools/
|   `-- collection/        # summarization scripts and collection status notes
|-- roadmap/
|   `-- plans/             # submission and reading-planning notes
`-- site/
    `-- index.html         # visual landing page for GitHub Pages or local preview
```

Raw source snapshots, imported working copies, browser captures, and cloned code repositories are intentionally not tracked in git. Code availability is captured as repository/project URLs in the CSV tables. The source bundle is kept separately for cloud storage.

## Collection Standard

The tables separate broad official awards from the strict best-paper reading signal.

| Scope | Rule |
|---|---|
| CCF-A | Broad official-award scope: Best Paper, Best Student Paper, Outstanding, Distinguished, Honorable Mention, Artifact, and equivalent official awards may be collected. |
| CCF-B | Narrower reading scope: prioritize Best Paper, Best Student Paper, and Outstanding Paper. Honorable/Artifact/Distinguished awards are not bulk-included unless explicitly useful. |
| Strict count | Excludes honorable mention, artifact-only, and community-style awards. Keeps Best Paper, Best Student Paper, Outstanding Paper, and Marr Prize style awards. |
| Evidence | Search snippets are not proof. Prefer official awards/program/proceedings pages, official publisher pages, OpenReview, ACL Anthology, USENIX, ACM, IEEE, or first-party author/institution pages. |

## Regenerate Stats

```bash
python3 tools/collection/summarize_best_papers.py collections/2024/ccf_ab_2024_best_papers_master.csv
python3 tools/collection/summarize_best_papers.py collections/2025/ccf_ab_2025_best_papers_master.csv
python3 tools/collection/summarize_best_papers.py collections/2026/ccf_ab_2026_best_papers_master.csv
```

PDFs and other binary research artifacts are tracked with Git LFS:

```bash
git clone https://github.com/Jing-XING/best-paper-repo.git
cd best-paper-repo
git lfs pull
```
