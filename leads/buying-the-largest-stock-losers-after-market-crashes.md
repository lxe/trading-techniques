# Buying the largest stock losers after market crashes

**Lead W085**

Market-wide liquidation could push individual losers below recoverable levels. A broad market bounce on the same dates can imitate this effect.

## Proposed rule

After a completed SPY decline exceeding 2%, 2.5% or 3%, rank historical large-cap members by their daily losses. Buy five, ten or fifteen of the worst names from idle reserves for one to three sessions. Enforce the existing stress limit and test next-open fills.

## Comparison

Buy SPY on exactly the same dates. Reverse stock selection to buy winners instead and compare earlier history with 2016–2024.

## Recorded result

All fourteen later comparisons against matched SPY exposure failed. Next-open variants also lost. Earlier results in 2008–2015 had looked favorable, so pooling both periods would obscure the failure.

## Research value

2 + 3 + 2 + 1 — A matched event-date benchmark distinguishes selective reversal from a generic recovery after a market decline.

Reproducibility 1/2 — The reported 2016–2024 one-session screens compare the 2% trigger and ten-stock selection with two controls. Next-open results were evaluated separately.

| Trade | Sharpe | Drawdown magnitude |
| --- | --- | --- |
| Ten losers | 0.12 | 23.4% |
| Winners | 0.25 | 16.3% |
| SPY | 0.51 | 11.55% |

## Related techniques

- [Filtering pullbacks by position within the daily range](../techniques/signals/range-position.md)

## Related leads

- [Off-exchange volume share with split-consistent denominators](off-exchange-volume-share-with-split-consistent-denominators.md)
- [Testing momentum after a falling market rebounds](testing-momentum-after-a-falling-market-rebounds.md)
- [Weekly stock reversals excluding large news moves](weekly-stock-reversals-excluding-large-news-moves.md)

## Sources

- [Hard to Fool: A Bounded LLM Research Loop for Quantitative Finance, and What Two Dozen Campaigns Found](https://arxiv.org/abs/2611.06607)
