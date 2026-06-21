# CCF A/B Best Paper Observatory

[中文简介](README.md) | [Visual index](site/index.en.html) | [2024](collections/2024/) | [2025](collections/2025/) | [2026](collections/2026/) | [Venues](metadata/venues/) | [Tools](tools/collection/)

This repository is a curated research corpus for tracking official CCF A/B conference award papers across 2024-2026. It is designed for topic discovery, paper tracking, and fast reading: which venues have announced awards, which papers deserve priority reading, whether PDFs and code are available, and whether the collection evidence is auditable.

## Snapshot

| Year | Entries | Unique titles | Strict best/outstanding | PDF links | Local PDFs | Code/project links | Covered venues | CCF mix |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| 2024 | 128 | 128 | 101 | 123 | 113 | 76 | 59 | A 77 / B 51 |
| 2025 | 526 | 516 | 266 | 333 | 77 | 147 | 136 | A 343 / B 183 |
| 2026 | 24 | 24 | 19 | 22 | 21 | 14 | 5 | A 24 / B 0 |
| **Total** | **678** | **668** | **386** | **478** | **211** | **237** | **200 conference-years** | **A 444 / B 234** |

2026 coverage is intentionally sparse because many 2026 conferences have not happened or have not announced awards yet. The unique-title total is a per-year sum, not a global cross-year deduplication.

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
    `-- index.html         # Chinese visual landing page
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
