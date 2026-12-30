"""Reconstruct the optimizer comparison from anonymous results, without a simulator."""

import csv
import math
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
METHODS = ("adaptive", "uniform")
SEARCHES = range(1, 9)
GENERATIONS = range(1, 25)
BATCH = 192


def require(ok, message):
    if not ok:
        raise ValueError(message)


def rows(name):
    with (HERE / name).open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            require(None not in row and None not in row.values(), f"Bad row in {name}")
            yield row


def positions(marks, size):
    """The same position in each string denotes the same proposal within a batch."""
    require(len(marks) == size and set(marks) <= {"X", "."}, "Invalid result flags")
    return {i for i, x in enumerate(marks) if x == "X"}


def batches(name):
    result = {}
    for r in rows(name):
        key = int(r["search"]), r["method"], int(r["generation"])
        require(key not in result, f"Duplicate batch {key}")
        result[key] = r
    expected = {(s, m, g) for s in SEARCHES for m in METHODS for g in GENERATIONS}
    require(result.keys() == expected, f"Unexpected batches in {name}")
    return result


def compare():
    screen = batches("screen.csv")
    replay = batches("account.csv")
    totals = defaultdict(Counter)
    best = defaultdict(lambda: -math.inf)
    batch_bound = 0
    for key, row in screen.items():
        s, m, _ = key
        pos = positions(row["positive"], BATCH)
        peak = float(row["best"])
        require(math.isfinite(peak) and (peak > 0) == bool(pos), f"Bad maximum {key}")
        best[s, m] = max(best[s, m], peak)
        account = replay[key]
        growth = positions(account["growth"], BATCH)
        higher = positions(account["volatility_up"], BATCH)
        joint = positions(account["joint"], BATCH)
        require(joint <= growth - higher, f"Inconsistent joint result {key}")
        batch_bound += max(0, len(growth) - len(pos))
        totals[s, m].update(
            tested=BATCH,
            positive=len(pos),
            growth=len(growth),
            both=len(pos & growth),
            missed=len(growth - pos),
            higher=len(growth & higher),
            passed=len(joint),
        )

    print("Search   Adaptive    Uniform   Positive   Growth   Both   Missed")
    victories = 0
    for s in SEARCHES:
        a, u = (best[s, m] for m in METHODS)
        victories += a > u
        t = totals[s, "adaptive"] + totals[s, "uniform"]
        print(
            f"{s:6} {a:10.6f} {u:10.6f} {t['positive']:10} {t['growth']:8}"
            f" {t['both']:6} {t['missed']:8}"
        )

    all_rows = Counter()
    for m in METHODS:
        subtotal = sum((totals[s, m] for s in SEARCHES), Counter())
        target = (123, 1700, 110) if m == "adaptive" else (2, 108, 1)
        require(
            (subtotal["positive"], subtotal["growth"], subtotal["both"]) == target
            and subtotal["tested"] == 36864
            and all(totals[s, m]["positive"] == 0 for s in range(5, 9)),
            f"Unexpected screening results for {m}",
        )
        all_rows.update(subtotal)
        print(
            f"{m}: {subtotal['tested']:,} trials, {subtotal['positive']} positive,"
            f" {subtotal['growth']:,} growth winners, {subtotal['both']} both"
        )
    n, p, g, both, missed, higher, passed = (
        all_rows[k]
        for k in ("tested", "positive", "growth", "both", "missed", "higher", "passed")
    )
    lower = max(0, g - p)
    require(
        (victories, n, p, g, higher, passed) == (8, 73728, 125, 1808, 1808, 0),
        "Search or account totals changed",
    )
    require(
        (lower, batch_bound, both, missed) == (1683, 1684, 111, 1697),
        "Screening comparison changed",
    )
    print(f"Adaptive maximum wins: {victories}/{len(SEARCHES)}")
    print(
        f"Minimum missed by counts: {lower:,} ({lower / g:.2%}), by batch: {batch_bound:,}"
    )
    print(f"Matched misses: {missed:,} ({missed / g:.2%})")
    print(f"Growth recall: {both / g:.2%}, precision: {both / p:.2%}")
    print(f"Growth winners with higher volatility: {higher:,}")
    print(f"Joint passes: {passed}. Joint recall is undefined.")
    return n


def transfer():
    seen = set()
    qualified = Counter()
    passed = Counter()
    tested = 0
    for r in rows("transfer.csv"):
        key = r["family"], r["method"]
        n, q = int(r["tested"]), int(r["qualified"])
        require(
            key not in seen and key[1] in METHODS and n == 12 * BATCH and 0 <= q <= n,
            f"Invalid family row {key}",
        )
        seen.add(key)
        tested += n
        qualified[key[1]] += q
        groups = [positions(r[k], q) for k in ("delay", "sizes", "dip", "impact")]
        passed[key[0]] += len(set.intersection(*groups))
    require(
        len(seen) == 12 and len(passed) == 6 and tested == 27648, "Incomplete families"
    )
    require(
        qualified == {"adaptive": 36, "uniform": 1} and sum(passed.values()) == 11,
        "Transfer totals changed",
    )
    print(
        f"{tested:,} second-search proposals, {sum(qualified.values())} qualified,"
        f" {sum(passed.values())} passed all transfers"
    )
    for family, count in passed.items():
        print(f"  {family}: {count}")
    return tested


def selection():
    bounds, adjusted = [], []
    finalists = list(rows("selection.csv"))
    pooled = [r for r in finalists if int(r["pooled_passes"]) == 8]
    require(len(finalists) == 17 and len(pooled) == 2, "Finalist counts changed")
    for r in pooled:
        print(
            f"{r['family']} in 2024: {float(r['later_growth']):.2%}"
            f" against {float(r['later_control']):.2%}"
        )
    for block in (20, 40):
        for r in finalists:
            mean = float(r["mean_log_bp"])
            se, critical, lower, p = (
                float(r[f"{field}_{block}"])
                for field in ("se_bp", "critical", "lower95_bp", "p_adjusted")
            )
            require(
                se > 0 and critical > 0 and 0 <= p <= 1, "Invalid selection statistic"
            )
            bound = mean - se * critical
            require(
                math.isclose(bound, lower, rel_tol=0, abs_tol=1e-12), "Bad lower bound"
            )
            bounds.append(bound)
            adjusted.append(p)
    require(max(bounds) < 0 and min(adjusted) == 0.867, "Selection summary changed")
    print(f"Highest of {len(bounds)} lower bounds: {max(bounds):.4f} bp per day")
    print(f"Smallest reported adjusted p-value: {min(adjusted):.3f}")


if __name__ == "__main__":
    original, later = compare(), transfer()
    # The statistical comparison covered only the first seven original searches.
    burden = original - len(METHODS) * len(GENERATIONS) * BATCH + later
    print(f"Trials in the selection comparison: {burden:,}")
    selection()
