# Inverse volatility weights with a position ceiling

Allocate a long-only budget across assets by inverse volatility while respecting a hard ceiling per asset. The budget and ceiling are fractions of account equity. Exclude missing or invalid estimates before scoring. For valid estimates use the same annualization and a positive floor so an almost constant series cannot absorb the entire budget.

For nonnegative budget and cap, the following loop returns both target weights and unused budget. Use a deterministic symbol order for floating-point sums.

```text
free = set of eligible assets
remaining = budget
weight = zero for every asset
score[i] = 1 / max(volatility[i], floor)
while free is nonempty and remaining > 0:
    total = sum(score[i] for i in free)
    proposed[i] = remaining * score[i] / total  for i in free
    hit = {i in free where proposed[i] > cap}
    if hit is empty:
        assign proposed to free assets
        remaining = 0
        break
    assign cap to every asset in hit
    remaining -= cap * size(hit)
    remove hit from free
```

## Why the ceiling can bind twice

Suppose four eligible assets have inverse volatility scores of 8, 4, 2 and 1. The portfolio can invest 100% and caps each asset at 35%. Proportional allocation initially gives the first asset 53.33%. Freeze it at 35%. The second asset now claims 4/7 of the remaining 65%, or 37.14%, so it too must be frozen at 35%. The final 30% splits between the last two in the ratio 2 to 1, producing weights of 35%, 35%, 20% and 10%.

In a unit test, remove the last two assets and repeat the process. Both survivors reach 35% and 30% remains unallocated. End the loop when there are no unfrozen scores. Check that each final weight respects its ceiling, that any two positive uncapped weights preserve their score ratio and that invested weight plus the reserve equals the declared budget within rounding tolerance.

## Research value

1 + 2 + 1 + 1 — Clipping and renormalizing can immediately break the same allocation cap.

## Project evidence

- [Market residual ranking and a second factor](../../cases/ranking.md)
- [Trend whipsaw and inactive allocations](../../cases/trend.md)

## Related techniques

- [Separate entry and retention ranks](../signals/rank-retention.md)
- [Preserving unused allocation when a signal turns off](../portfolio/inactive-budget.md)
- [Applying a trend filter to hierarchical risk allocations](../portfolio/cluster-risk-allocation.md)
- [Momentum measured over the older half of the year](../signals/intermediate-momentum-window.md)
- [Balancing market sensitivity across low- and high-beta stocks](../portfolio/sector-beta-spread.md)
