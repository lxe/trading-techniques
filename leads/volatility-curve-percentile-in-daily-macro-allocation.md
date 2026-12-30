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

## Sources

- [Hedging demand and market intraday momentum](https://ideas.repec.org/a/eee/jfinec/v142y2021i1p377-403.html)
