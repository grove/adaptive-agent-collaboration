"""Summarize operator-recorded native AAC trials without running candidates."""

import argparse
import csv
import math
import statistics
import sys
from collections import defaultdict

GROUP = ("task", "setup", "condition")
COUNTS = ("tokens", "handoffs", "reassignments", "unnecessary_delegations", "rework")
METRICS = ("seconds", "cost", "human_minutes", "review_wait_seconds", *COUNTS)
FIELDS = (*GROUP, "run", "outcome", *METRICS, "notes")
OUTCOMES = ("accepted", "failed", "incomplete")


def summarize(source):
    reader = csv.DictReader(source, strict=True)
    if sorted(reader.fieldnames or []) != sorted(FIELDS):
        raise ValueError(f"expected columns {','.join(FIELDS)}")
    groups = defaultdict(list)
    seen = set()
    for row in reader:
        try:
            if None in row or None in row.values():
                raise ValueError("wrong field count")
            row = {key: value.strip() for key, value in row.items()}
            key = tuple(row[k] for k in GROUP)
            identity = (*key, row["run"])
            if not all(identity):
                raise ValueError("missing task, setup, condition or run")
            if identity in seen:
                raise ValueError("duplicate run")
            seen.add(identity)
            if row["outcome"] not in OUTCOMES:
                raise ValueError("invalid outcome")
            for field in METRICS:
                raw = row[field]
                if not raw:
                    row[field] = None
                    continue
                value = int(raw) if field in COUNTS else float(raw)
                if value < 0 or not math.isfinite(value):
                    raise ValueError(f"invalid {field}")
                row[field] = value
            groups[key].append(row)
        except (ValueError, OverflowError) as exc:
            raise ValueError(f"line {reader.line_num}: {exc}") from exc
    if not groups:
        raise ValueError("no trials")
    result = []
    for key, rows in sorted(groups.items()):
        outcomes = [r["outcome"] for r in rows]
        counts = [outcomes.count(o) for o in OUTCOMES]
        record = [*key, len(rows), *counts, round(counts[0] / len(rows), 6)]
        for field in METRICS:
            values = [r[field] for r in rows if r[field] is not None]
            record.extend([statistics.median(values) if values else "", len(values)])
        result.append(record)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trials", help="CSV file of trial observations")
    args = parser.parse_args()
    try:
        with open(args.trials, newline="", encoding="utf-8-sig") as source:
            results = summarize(source)
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    writer = csv.writer(sys.stdout)
    columns = [name for m in METRICS for name in (f"median_{m}", f"n_{m}")]
    writer.writerow([*GROUP, "runs", *OUTCOMES, "acceptance_rate", *columns])
    writer.writerows(results)


if __name__ == "__main__":
    main()
