# Asymmetry in deferred commodity futures

**Lead S1365**

Persistent return skewness may distinguish commodities with different insurance demand.

## Proposed rule

Use identified second-month crude oil, natural gas, gasoline, heating oil, corn, soy and live cattle futures. Rank markets by negative trailing return skewness over 126 and 252 sessions, excluding artificial jumps at contract switches.

## Comparison

Compare twelve-month cross-sectional momentum and 21-day reversal. Inspect early and late samples independently.

## Recorded result

Over 2015–2026 ranking deferred contracts by negative 252-day skewness scored 0.360 Sharpe versus 0.159 for 126 days. The longer lookback was negative in 2015–2019. Twelve-month momentum scored 0.058 and short reversal −0.180.

## Research value

2 + 2 + 1 + 1 — Removing roll jumps permits a useful horizon comparison, and the longer skew signal still fails early.

## Related techniques

- [Ranking futures by trailing return skewness](../techniques/signals/futures-tail-asymmetry.md)
- [Keeping futures signals on identifiable contracts](../techniques/data/contract-identity.md)

## Related leads

- [Monthly ranking by futures return skewness](monthly-ranking-by-futures-return-skewness.md)

## Sources

- [The Skewness of Commodity Futures Returns](https://openaccess.city.ac.uk/id/eprint/18653/)
