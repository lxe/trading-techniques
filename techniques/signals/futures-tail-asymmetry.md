# Ranking futures by trailing return skewness

A skewness sort tests whether markets with a history of occasional large losses subsequently outperform markets with occasional large gains. It trades the underlying futures directly. The statistic describes the distribution of historical returns.

## Example cross-sectional sort

At month-end take 126 completed daily returns per underlying from a consistent sequence of contracts. At a roll, compute each return within a single contract. For a reproducible uncorrected moment estimate, subtract the sample mean from every return and call those deviations d.

    variance = mean(d²)
    skewness = mean(d³) / variance raised to the power 1.5

Use the same divisor of 126 in both means. Exclude missing histories and zero variance. For illustration, require at least eight markets and buy the three lowest scores while selling the three highest. Break ties by permanent instrument identifier. Allocate half the gross budget to each side in proportion to inverse standard deviation. Translate dollar targets to contracts using known prices and multipliers, round down in absolute value and execute after all settlements are available. Record residual exposures after rounding and hold until the next monthly sort or a required roll.

## Diagnosing rank turnover

Imagine two commodities with comparable ordinary volatility. One has occasional sharp losses and the other occasional price spikes. In standardized units a single −5 observation contributes −125 to the sum of cubes, while five −1 observations together contribute only −5. If that outlier leaves a 126-day window on the next rebalance, the rank can jump even when the latest price barely moves. Preserve yesterday’s calculation to identify changes driven by expirations of old data.

A bad settlement, a synthetic roll jump or a denominator near zero can dominate the entire rank. In a universe of eight contracts, choosing three per side also leaves limited separation between the groups. A portfolio tilted toward one group of related commodities can acquire a directional economic exposure that is difficult to see in average equity beta.

Inspect the largest contributions to the third moment and trace them to contract-level prices. Record the rank with the most influential observation omitted as a diagnostic. Compare six- and twelve-month windows and report turnover caused by stale shocks rolling out. Break down long and short results by asset family.

## Research value

1 + 1 + 1 + 1 — Asymmetry estimates are sensitive to construction of the rolled price history.

## Project evidence

- [Ranking futures by trailing return skewness](../../cases/study-futures-tail-asymmetry.md)

## Related techniques

- [Measuring dependence on a single crisis](../validation/event-concentration.md)
- [Keeping futures signals on identifiable contracts](../data/contract-identity.md)
