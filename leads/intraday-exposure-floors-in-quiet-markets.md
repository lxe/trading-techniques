# Intraday exposure floors in quiet markets

**Lead L007**

Low volatility can raise inverse-volatility sizing while small breakouts repeatedly reverse.

## Proposed rule

Test daily sizing floors of 0.7%, 0.8% and 1% and minimum checkpoint bands of 20, 25 or 30 bp. Separately divide absolute 20-day price displacement by total absolute daily changes through yesterday. Halve or suppress entries below 0.15, 0.20 or 0.25 efficiency when daily volatility is below 0.9%.

## Comparison

Check a five-day variance ratio alternative and a separate 200-day trend condition for dip entries.

## Recorded result

The daily floor made no difference through 0.010. The checkpoint floor lowered seven-year Sharpe from 1.72 to 1.51. Restricting the reversal trade to uptrends lowered 19-year annual growth from 3.50% to 1.82%.

## Research value

2 + 2 + 1 + 1 — A sizing floor had no impact while a checkpoint floor reduced Sharpe, isolating two superficially similar volatility constraints.

## Sources

- [Quantpedia tests of calendar and trend effects on internal bar strength since 2013](https://quantpedia.com/the-internal-bar-strength-effect-revisited-ii-calendar-and-trend-robustness-of-the-ibs-after-2013/)
