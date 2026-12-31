# Borrow-sensitive decay of opposing leveraged funds

**Lead L108**

Compounding losses in opposite daily-reset funds might exceed the cost of borrowing both legs.

## Proposed rule

Short equal dollars of each triple Nasdaq and semiconductor fund pair. Target pair size of 8% divided by three times the underlying’s prior 60-day annualized volatility, bounded at 10–40%. Test suspending trades when one-month to three-month implied volatility reaches 1.05 or the absolute 21-day move reaches two standard deviations.

## Comparison

Compare long pairs, direct underlying shorts and a year-lagged filter. Stress borrow.

## Recorded result

The unconditional paired short earned 0.29 Sharpe over 2015–2024, dropping to −0.19 without the five best months and −0.04 at double costs. Adding the trend filter yielded −0.21 even at ordinary costs.

## Research value

1 + 2 + 1 + 1 — A borrow stress and a best-month exclusion test whether paired fund decay is actually available to short sellers.

## Project evidence

- [Path dependence in opposing leveraged funds](../cases/study-leveraged-pair-decay.md)

## Related techniques

- [Path dependence in opposing leveraged funds](../techniques/signals/leveraged-pair-decay.md)

## Sources

- [Path-Dependence of Leveraged ETF Returns](https://doi.org/10.1137/090760805)
- [The pricing and performance of leveraged exchange-traded funds](https://ideas.repec.org/a/eee/jbfina/v35y2011i4p966-977.html)
- [The Dynamics of Leveraged and Inverse Exchange-Traded Funds](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1539120)
