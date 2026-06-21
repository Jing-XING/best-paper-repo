# CCF A/B Best Papers

[中文简介](README.md) | [Visual index](site/index.en.html) | [2024](collections/2024/) | [2025](collections/2025/) | [2026](collections/2026/) | [Venues](metadata/venues/) | [Maintenance tools](tools/collection/)

This repository collects CCF A/B conference best papers and related award papers from 2024-2026. It keeps titles, authors, award types, PDFs, code/project links, verification status, and venue coverage in one place for topic selection, reading, and follow-up completion work.

Typical uses:

- **Find recent award papers**: browse papers by CCF A/B venue, year, and award type across systems, AI, databases, networking, security, HCI, theory, and related areas.
- **Prepare topic-selection material**: start from Best Paper, Best Student Paper, Outstanding Paper, and similar awards, then use PDF, code, and venue metadata to decide what to read next.
- **Create a reading list**: use the `reading_priority` files and strict-award counts to separate “officially awarded” from “read first”.
- **Check PDF and code availability**: see which papers have local PDFs, which only have public links, and which still lack code or artifact evidence.
- **Continue completion work**: each row keeps verification status, evidence source, PDF status, and code status so missing material can be filled in later.

## Snapshot

| Year | Entries | Unique titles | Strict best/outstanding | PDF links | Local PDFs | Code/project links | Covered venues | CCF mix |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| 2024 | 128 | 128 | 101 | 123 | 113 | 76 | 59 | A 77 / B 51 |
| 2025 | 526 | 516 | 266 | 333 | 77 | 147 | 136 | A 343 / B 183 |
| 2026 | 24 | 24 | 19 | 22 | 21 | 14 | 5 | A 24 / B 0 |
| **Total** | **678** | **668** | **386** | **478** | **211** | **237** | **200 conference-years** | **A 444 / B 234** |

2026 coverage is intentionally sparse because many 2026 conferences have not happened or have not announced awards yet. The unique-title total is a per-year sum, not a global cross-year deduplication.

## How To Use It

| Goal | Suggested entry point |
|---|---|
| Inspect the complete yearly dataset | `collections/<year>/ccf_ab_<year>_best_papers_master.csv` |
| Share a cleaner public yearly table | `collections/<year>/ccf_ab_<year>_best_papers.csv` |
| Select papers for priority reading | `collections/<year>/ccf_ab_<year>_reading_priority.csv` |
| Continue PDF or code completion | `collections/<year>/pdf_code_remaining_current.csv` or `ccf_ab_<year>_remaining_gaps_current.csv` |
| Open downloaded papers directly | `collections/<year>/pdfs/` |
| Check CCF venues, journals, and submission targets | `metadata/venues/` |
| Recompute statistics or inspect maintenance notes | `tools/collection/` |

## Data Scope

The repository separates broad official awards from a narrower reading scope. This preserves official award coverage while preventing the reading queue from being diluted by Honorable Mention, Artifact, Community Award, and similar auxiliary award categories.

| Scope | Rule |
|---|---|
| CCF-A | Broad official-award scope: Best Paper, Best Student Paper, Outstanding, Distinguished, Honorable Mention, Artifact, and equivalent official awards may be collected. |
| CCF-B | Narrower reading scope: prioritize Best Paper, Best Student Paper, and Outstanding Paper. Honorable/Artifact/Distinguished awards are not bulk-included unless they are clearly useful for topic discovery. |
| Strict count | Excludes honorable mention, artifact-only, and community-style awards. Keeps Best Paper, Best Student Paper, Outstanding Paper, and Marr Prize style awards. |
| Evidence | Search snippets are not proof. Prefer official award pages, conference programs, proceedings, publisher pages, OpenReview, ACL Anthology, USENIX, ACM, IEEE, or first-party author/institution pages. |
| Code status | Count only repositories, project pages, artifacts, or upstream implementation links that are clearly associated with the paper. Generic search results are not treated as code evidence. |

## Repository Map

```text
.
|-- collections/
|   |-- 2024/              # confirmed 2024 awards, PDFs, reading priority, gaps
|   |-- 2025/              # 2025 award papers, PDF/code status, metrics
|   `-- 2026/              # early confirmed awards plus tracking skeleton
|-- metadata/
|   |-- venues/            # CCF A/B venue lists and journal/conference metadata
|   `-- reference/         # supporting review/reference notes
|-- tools/
|   `-- collection/        # summarization scripts, manual lookup batches, audit notes
|-- roadmap/
|   `-- plans/             # reading, submission, and topic-planning notes
`-- site/
    `-- index.html         # Chinese visual landing page
```

Raw source snapshots, imported working copies, browser download leftovers, and locally cloned code repositories are intentionally not tracked in git. Code availability is captured as repository/project URLs in the CSV tables. The source bundle is packaged separately for cloud storage.

## Maintenance

Statistics are generated from the master CSV files with a small script, so counts can be recomputed after adding PDFs, code links, or newly announced venues:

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
