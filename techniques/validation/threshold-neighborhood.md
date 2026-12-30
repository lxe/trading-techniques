# Testing a neighborhood around a cutoff

Determine whether a cutoff captures a repeatable change in behavior or just includes one unusually profitable observation. Freeze the neighborhood, comparison operator, input precision and control rules before scoring the versions.

## Specify the decision rule

Suppose x is an indicator measured in index points and w is the target exposure before applying the gate. For an increasing rule, an illustrative comparison is

| Variant | Target when x is available |
|---|---|
| Hard threshold c in 18, 19, 20, 21, 22 | w if x ≥ c, otherwise zero |
| Continuous ramp | `w × clip((x − 18) / 4, 0, 1)` |
| Gate removed | w |
| Component removed | zero |

Here clip limits the value to the inclusive interval from zero to one. Specify whether a failed gate prevents new entries only or also closes existing positions. Keep the same missing-data policy across gated variants. Record missing observations separately and do not convert them to zero-valued indicators.

## Explain the shape of the result

Replay each version with identical sessions, initial positions, financing and costs. In threshold order report eligible observations, exact equalities, changes in gate state, accepted orders, gross exposure, turnover and net score. Count a crossing only when consecutive valid observations change sides. Flag any intervening missing observation rather than interpolating through it.

If only 20 performs well, compare its decisions with 19 and 21. An observation of exactly 20 passes both 19 and 20 but fails 21. It can explain the change on one side only. Identify the first differing order and trace subsequent effects through holdings and costs. Report the result after excluding each year in turn.

A ramp added after seeing a peak is another selected candidate. Record the full search, including a gate-free comparison when the most permissive endpoint wins.

## Research value

0 + 2 + 0 + 1 — Nearby settings quickly reveal a result that depends on a single cutoff.

## Project evidence

- [Intraday bands and lagged volatility threshold](../../cases/breakout.md)
- [Funding intraday trades with idle cash](../../cases/sweep.md)
- [Trend whipsaw and inactive allocations](../../cases/trend.md)

## Related techniques

- [Counting decisions a rule actually changes](../design/intervention-counts.md)
- [Tracking reused data and sign reversals](../design/selection-history.md)
- [Testing a boundary winner against removal and excess exposure](../design/endpoint-falsifiers.md)
- [Sizing trends when fast and slow returns disagree](../signals/fast-slow-states.md)
- [Pausing pairs trades after a change in spread behavior](../signals/spread-change-detection.md)
- [Monthly rebalance sensitivity to exchange session offsets](../validation/monthly-session-offsets.md)
- [Limiting the number of parents from one parameter family](../optimization/family-quota.md)
