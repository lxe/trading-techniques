# Prior volatility threshold for fresh breakouts

**Lead L152**

Quiet equity sessions may generate frequent breakouts too small to cover costs.

## Proposed rule

Use the preceding official VIX close, requiring at least 15 points for fresh Nasdaq or semiconductor positions. Alternatively halve intended size below 15. Keep existing exits independent of the threshold. Test cutoffs from 13 through 16.

## Comparison

Compare all days, only low-volatility days and a minimum historical movement threshold without VIX. Stress across double and triple costs.

## Recorded result

A prior volatility index threshold of 15 cut the reported intraday trade count from 809 to 629. The portfolio subsequently adopted 13.5 after weak results around 15. The 2025–2026 period informed that change, so it cannot independently validate the lower threshold.

## Research value

1 + 3 + 1 + 1 — The entry count quantifies turnover savings while the subsequent threshold revision exposes reuse of the evaluation period.

## Project evidence

- [Intraday bands and lagged volatility threshold](../cases/breakout.md)

## Related techniques

- [Testing history queries at the decision clock](../techniques/data/history-boundary.md)
- [Breakout bands by time of day](../techniques/signals/checkpoint-breakout.md)
- [Conditioning new entries on the overnight gap](../techniques/signals/gap-alignment.md)
- [Reducing trend size after repeated crossings](../techniques/signals/whipsaw-ramp.md)
- [Testing a neighborhood around a cutoff](../techniques/validation/threshold-neighborhood.md)

## Sources

- [Hedging demand and market intraday momentum](https://ideas.repec.org/a/eee/jfinec/v142y2021i1p377-403.html)
- [The Loop-Gain Matrix: Coupled Rebalancing Feedback and the Blind Spots of Scalar Stability Monitoring](https://arxiv.org/abs/2608.22768)
