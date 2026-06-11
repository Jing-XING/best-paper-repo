#!/usr/bin/env python3
import csv
import sys
from collections import Counter
from pathlib import Path


def read_rows(path: Path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def has_value(row, key):
    return bool((row.get(key) or "").strip())


def strict_award(row):
    award = (row.get("奖项类型") or "").lower()
    if any(x in award for x in ["honorable", "artifact", "community"]):
        return False
    return any(
        x in award
        for x in ["best paper", "best student paper", "outstanding paper", "marr prize"]
    )


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: summarize_best_papers.py <tracking.csv>")
    path = Path(sys.argv[1])
    rows = read_rows(path)
    with_titles = [r for r in rows if has_value(r, "论文题名")]
    print(f"file: {path}")
    print(f"rows: {len(rows)}")
    print(f"confirmed_title_rows: {len(with_titles)}")
    print(f"unique_titles: {len(set(r.get('论文题名', '') for r in with_titles))}")
    print(f"strict_award_rows: {sum(1 for r in with_titles if strict_award(r))}")
    print(f"with_pdf_link: {sum(1 for r in with_titles if has_value(r, 'PDF链接'))}")
    print(f"with_local_pdf: {sum(1 for r in with_titles if has_value(r, '本地PDF'))}")
    print(f"with_code: {sum(1 for r in with_titles if has_value(r, '代码仓库'))}")
    print("ccf_level:", dict(Counter(r.get("CCF等级") or "未填" for r in with_titles)))
    print("verification:", dict(Counter(r.get("核验状态") or "未填" for r in rows)))
    print("award_status:", dict(Counter(r.get("奖项公布状态") or "未填" for r in rows)))
    covered = {r.get("会议简称") for r in with_titles if r.get("会议简称")}
    print(f"covered_conferences: {len(covered)}")


if __name__ == "__main__":
    main()
