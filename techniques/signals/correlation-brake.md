# Scaling exposure as sector correlations rise

A correlation brake reduces exposure when sectors that usually diversify one another begin moving together. The statistic compares recent co-movement with its longer history. Both estimates must use the same sector pairs.

## Estimating the ratio

For illustration, start with nine sector funds. After each close, align their daily total returns on the exchange calendar. Retain funds with 252 completed returns and positive sample variance over both the last 20 and last 252 sessions. For each window, average the Pearson correlations of the K × (K − 1) / 2 distinct unordered pairs. Exclude the diagonal, whose values are always one for valid series.

Here is one possible response curve. These are example parameters. A ratio of one leaves exposure unchanged, and a sufficiently high ratio halves the target.

    ratio = short mean / max(long mean, 0.10)
    multiplier = max(0.5, 1 − 0.4 × max(0, ratio − 1))
    next opening target = base weight × multiplier

## A three-sector arithmetic check

For three funds, let the short correlations be 0.8, 0.7 and 0.6, with long correlations 0.4, 0.3 and 0.35. Their means are 0.70 and 0.35. The ratio of two produces a multiplier of 0.6, taking a 70% target to 42%. Removing one of those funds removes two of three pairs. A comparison against the old three-pair long mean could then appear to signal a change even with unchanged correlations.

## Missing history

For a nine-fund test, one possible policy requires six complete funds. Persist the last valid multiplier and its observation date. Below six funds, carry the previous value for one session, then apply the minimum multiplier until data recover. Use that minimum at a cold start with no saved state. This is a separate policy choice from the correlation formula.

Check a simulated common shock and a broken feed separately. Log both raw means, denominator after flooring, sector identities and age of any saved estimate. Compare with a fixed exposure of similar average size and a volatility-only rule over identical dates.

## Research value

1 + 2 + 1 + 1 — Comparing short and long correlation estimates distinguishes a change from a permanently high level.

## Method reference

[Quantpedia, Correlation Acceleration](https://quantpedia.com/correlation-acceleration-detecting-market-stress-through-rising-etf-correlations/)

## Project evidence

- [Sector correlation stress response](../../cases/correlation.md)
- [Dynamic exposure multiplier retired after audit](../../cases/leverage.md)

## Related techniques

- [Tracing repeated use of a risk multiplier](../portfolio/risk-stacking.md)
- [Testing history queries at the decision clock](../data/history-boundary.md)
