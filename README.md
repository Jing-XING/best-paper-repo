# CCF A/B Best Papers Collection

This repository tracks the CCF A/B conference best-paper collection work for 2024-2026.

## Contents

- `best_papers_2024/`: 2024 master tables, tracking files, downloaded PDFs, and code/project references.
- `best_papers_2025/`: 2025 master tables, tracking files, downloaded PDFs, and code/project references.
- `best_papers_2026/`: 2026 master tables, tracking files, downloaded PDFs, and code/project references.
- `best_papers_tools/`: scripts and status documents used to summarize and audit the collection.
- `venues/`: CCF venue lists and supporting venue metadata.

Raw source snapshots, imported working copies, and cloned code repositories are intentionally excluded from git. Code availability is tracked as repository/project URLs in the CSV tables.

## Current Summary

| Year | Master rows | Unique titles | Strict award rows | PDF links | Local PDFs | Code/project links | Covered venues |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024 | 128 | 128 | 101 | 123 | 113 | 76 | 59 |
| 2025 | 526 | 516 | 266 | 333 | 77 | 147 | 136 |
| 2026 | 24 | 24 | 19 | 22 | 21 | 14 | 5 |

The summary is generated from:

```bash
python3 best_papers_tools/summarize_best_papers.py best_papers_2024/ccf_ab_2024_best_papers_master.csv
python3 best_papers_tools/summarize_best_papers.py best_papers_2025/ccf_ab_2025_best_papers_master.csv
python3 best_papers_tools/summarize_best_papers.py best_papers_2026/ccf_ab_2026_best_papers_master.csv
```

## Storage Note

PDFs and other binary research artifacts are tracked with Git LFS.
