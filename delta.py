import argparse
import json
import math
import statistics
import sys


def medians(data):
    if not isinstance(data, dict) or not data:
        raise ValueError("expected a nonempty benchmark object")
    result = {}
    for name, values in data.items():
        if not isinstance(values, list) or not values or any(
            type(x) not in (float, int) or not math.isfinite(x) or x <= 0
            for x in values
        ):
            raise ValueError(f"{name!r}: expected positive finite timings")
        result[name] = statistics.median(values)
    return result


def compare(before, after, limit):
    if not math.isfinite(limit) or limit < 0:
        raise ValueError("invalid percentage limit")
    a, b = medians(before), medians(after)
    if a.keys() != b.keys():
        raise ValueError(f"unmatched benchmarks: {sorted(a.keys() ^ b.keys())}")
    rows = []
    for name in sorted(a):
        change = (b[name] - a[name]) / a[name] * 100
        failed = change > limit and not math.isclose(change, limit, rel_tol=1e-12)
        rows.append((name, a[name], b[name], change, failed))
    return rows


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Compare median benchmark timings")
    p.add_argument("before", type=argparse.FileType(encoding="utf-8"))
    p.add_argument("after", type=argparse.FileType(encoding="utf-8"))
    p.add_argument("--limit", type=float, default=5)
    args = p.parse_args()
    try:
        rows = compare(json.load(args.before), json.load(args.after), args.limit)
    except (ValueError, OverflowError) as error:
        p.error(str(error))
    for name, old, new, delta, failed in rows:
        print(f"{name!r}: {old:g} -> {new:g} ({delta:+.3f}%)",
              "FAIL" if failed else "PASS")
    sys.exit(int(any(row[-1] for row in rows)))
