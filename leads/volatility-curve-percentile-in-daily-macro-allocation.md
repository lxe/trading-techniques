# Volatility-curve percentile in daily macro allocation

**Lead L159**

An implied volatility inversion may provide faster stress information than existing macro indicators.

## Proposed rule

Divide prior VIX by the prior three-month index. Subtract the ratio’s 252-day percentile rank from one. Blend 25% of that value with 75% of the existing three-indicator risk score. Apply only to daily macro exposure and leave monthly stock selection unchanged.

## Comparison

Compare inverted direction and require portfolio-level improvement at ordinary, doubled and tripled costs across both development and validation.

## Recorded result

Blending 25% of the volatility-curve percentile into the macro score reduced 2015–2024 portfolio Sharpe from 2.681 to 2.678. Giving all four indicators equal weight scored 2.664. A 15% blend scored 2.685, a small gain that disappeared at larger weights.

## Research value

0 + 1 + 1 + 1 — Nearby blend weights and higher costs expose the fragility of the smallest apparent gain.

Reproducibility 1/2 — The project’s 2015–2024 development runs report these portfolio Sharpe ratios at ordinary, double and triple trading costs. Compare each row with the control in the same column. The daily returns are unavailable.

| Variant | 1× | 2× | 3× |
|---|---:|---:|---:|
| Unchanged portfolio | 2.6810 | 2.4729 | 2.2605 |
| Four equal weights | 2.6642 | 2.4582 | 2.2441 |
| 15% blend | 2.6850 | 2.4747 | 2.2623 |
| 25% blend | 2.6775 | 2.4666 | 2.2512 |
| 35% blend | 2.6781 | 2.4695 | 2.2518 |

## Sources

- [Hedging demand and market intraday momentum](https://ideas.repec.org/a/eee/jfinec/v142y2021i1p377-403.html)
