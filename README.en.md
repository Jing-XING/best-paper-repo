# CCF A/B Best Papers

[中文简介](README.md) | [Visual index](site/index.en.html) | [2024](collections/2024/) | [2025](collections/2025/) | [2026](collections/2026/) | [Venue metadata](metadata/venues/) | [Tools](tools/collection/)

A collection of CCF A/B conference best papers and related award papers from 2024-2026. It keeps titles, authors, award types, PDFs, code/project links, verification status, and venue coverage.

## Current Counts

| Year | Paper rows | Covered venues | Strict count | Local PDFs | Code/project links | CCF mix |
|---|---:|---:|---:|---:|---:|---|
| 2024 | 128 | 59 | 101 | 113 | 76 | A 77 / B 51 |
| 2025 | 526 | 136 | 266 | 77 | 147 | A 343 / B 183 |
| 2026 | 24 | 5 | 19 | 21 | 14 | A 24 / B 0 |
| **Total** | **678** | **200 conference-years** | **386** | **211** | **237** | **A 444 / B 234** |

2026 has fewer rows because many conferences have not announced award papers yet.

## Open First

| Goal | File |
|---|---|
| Full yearly table | `collections/<year>/ccf_ab_<year>_best_papers_master.csv` |
| Shorter public yearly table | `collections/<year>/ccf_ab_<year>_best_papers.csv` |
| Reading order | `collections/<year>/ccf_ab_<year>_reading_priority.csv` |
| Missing PDF / code rows | `collections/<year>/ccf_ab_<year>_remaining_gaps_current.csv` |
| Downloaded PDFs | `collections/<year>/pdfs/` |
| Venue and journal metadata | `metadata/venues/` |
| Recompute counts | `tools/collection/summarize_best_papers.py` |

## Year Folders

| Folder | Paper rows | Covered venues | Local PDFs | Code/project links | Entry |
|---|---:|---:|---:|---:|---|
| `collections/2024/` | 128 | 59 | 113 | 76 | [2024 README](collections/2024/) |
| `collections/2025/` | 526 | 136 | 77 | 147 | [2025 README](collections/2025/) |
| `collections/2026/` | 24 | 5 | 21 | 14 | [2026 README](collections/2026/) |

## Layout

```text
.
|-- collections/           # yearly paper tables and PDFs
|-- metadata/venues/       # CCF venues, journals, and submission metadata
|-- tools/collection/      # count script and maintenance notes
|-- roadmap/plans/         # reading, submission, and topic notes
`-- site/                  # static index
```

Raw source snapshots, imported working files, and locally cloned code repositories are not committed. PDFs are managed with Git LFS.

```bash
git clone https://github.com/Jing-XING/best-paper-repo.git
cd best-paper-repo
git lfs pull
```
