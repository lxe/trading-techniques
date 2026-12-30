# Resampling contiguous blocks of realized portfolio returns

Estimate how clusters of realized account gains and losses could combine over a specified holding horizon. The unit sampled is a run of net portfolio returns. Trades and position sizes inside those returns remain as originally recorded.

## Sample consecutive sessions

Specify the desired horizon H in sessions, block length L, number of paths, seed and annualization factor A. Use an uninterrupted history of n valid fractional returns with `1 ≤ L ≤ n`. Keep flat sessions. Investigate missing valuations before treating rows as consecutive.

For each path, sample `ceil(H/L)` starting indices independently and uniformly with replacement from 0 through n − L inclusive. Append the next L observations beginning at each start and truncate to H. Index every component with this same vector to retain concurrent losses. Use the recorded account return for wealth unless component contributions reconcile exactly, including cash and costs.

If n = 100 and L = 20, a legal start of 80 includes the final observation. For H = 63, take three full blocks and the first three sessions of a fourth.

## Measure downside from the initial balance

Initialize wealth and peak at one and worst drawdown at zero. At each session update

```text
wealth = wealth × (1 + return)
peak   = max(peak, wealth)
worst  = min(worst, wealth / peak − 1)
```

A 6% opening loss therefore produces at least a 6% drawdown in magnitude. For positive terminal wealth use `wealth^(A/H) − 1` as annualized growth. Flag depletion separately and stop the path at nonpositive wealth. Do not compound through insolvency.

Report the depletion count, median growth among surviving paths and lower percentiles of signed worst drawdown. Repeat across block lengths. Verify that a last-day-only loss can appear in the sample. These results describe rearrangements of realized history. To recalculate signals at block boundaries, resample underlying market paths instead.

## Research value

2 + 2 + 1 + 1 — A resampled path can miss the last loss or understate a drawdown at inception.

## Method reference

- [Critiquing ten intraday strategy backtests, 2012–2026](https://www.reddit.com/r/algotrading/comments/1ytftrt/)

## Project evidence

- [Resampling contiguous blocks of realized portfolio returns](../../cases/study-realized-return-blocks.md)

## Related techniques

- [Joint block sampling for portfolio stress](../validation/joint-paths.md)
- [Paired block intervals for incremental performance](../validation/paired-bootstrap.md)
