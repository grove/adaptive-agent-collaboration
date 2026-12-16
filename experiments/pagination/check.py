"""Evaluator only. Run against an isolated candidate directory."""

import importlib.util
from itertools import combinations
from pathlib import Path
import sys


def check(page):
    universe = [(1, 1), (1, 2), (1, 3), (2, 1), (3, 2)]
    checked = 0
    for size in range(len(universe) + 1):
        for rows in combinations(universe, size):
            for limit in range(1, 6):
                cursor = None
                for start in range(0, max(size, 1), limit):
                    batch = list(rows[start:start + limit])
                    expected = (batch, batch[-1] if start + limit < size else None)
                    actual = page(list(reversed(rows)), limit, cursor)
                    if actual != expected:
                        raise AssertionError(
                            f"{rows=} {limit=} {cursor=} {expected=} {actual=}"
                        )
                    cursor = actual[1]
                checked += 1
    return checked


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 check.py PATH_TO_FEED_PY")
    spec = importlib.util.spec_from_file_location("candidate", Path(sys.argv[1]))
    candidate = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(candidate)
    print(f"Passed {check(candidate.page)} feed/limit combinations")
