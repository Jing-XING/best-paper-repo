# 工具

| 文件 | 用途 |
|---|---|
| `collection/summarize_best_papers.py` | 统计论文条目、严格统计、本地 PDF、代码链接、CCF 分布和覆盖会议数 |
| `collection/pdf_code_collection_status.md` | PDF / 代码补全状态记录 |
| `collection/manual_lookup_batches/` | 批次表 |
| `collection/manual_lookup_batches_round2/` | 第二轮批次表 |

## 统计命令

```bash
python3 tools/collection/summarize_best_papers.py collections/2024/ccf_ab_2024_best_papers_master.csv
python3 tools/collection/summarize_best_papers.py collections/2025/ccf_ab_2025_best_papers_master.csv
python3 tools/collection/summarize_best_papers.py collections/2026/ccf_ab_2026_best_papers_master.csv
```
