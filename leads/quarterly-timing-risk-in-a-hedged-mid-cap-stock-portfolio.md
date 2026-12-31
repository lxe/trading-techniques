# Quarterly timing risk in a hedged mid-cap stock portfolio

**Lead W055**

A stock ranking that transfers to another capitalization tier may still depend heavily on which month initiates each quarterly holding.

## Proposed rule

Exclude concurrent large-index members from the historical mid-cap set on each date. Require a share price of at least ten dollars and twenty-session average dollar volume of at least ten million dollars. First transfer four unchanged rankings for capital return, low days to cover, filing speed and off-exchange short volume on rising days. Compare the 50 strongest stocks with 50 shorts at the opposite end.

In a second test average only the ranks of capital return and low days to cover. Hold 30 leaders at 90% total weight and offset with a short mid-cap index futures position of equal notional.

## Comparison

Compare March, June, September and December rebalancing with three staggered quarterly portfolios. Require both to clear their own thresholds. The two inputs were chosen after examining the development sample.

## Recorded result

With 150 basis points of annual borrow and a twelve-basis-point half-spread, the four-input development portfolio recorded 0.35 Sharpe versus −1.15 with ranks reversed. The filing and short-volume inputs alone scored 0.01 and −0.51 respectively. Dropping those two inputs and changing the hedge made the next portfolio a new selection.

In 2025–2026 the single schedule failed its 0.25 Sharpe floor despite near-zero market beta and a large advantage over reversed ranks. The staggered version passed its own threshold. The combined requirement failed.

A separate portfolio replay also identified a financing problem. Shorting mid-cap futures left the portfolio’s existing large-cap index holdings intact. Financing the new stocks while carrying that hedge cost an estimated 2.55 percentage points per year. The large-cap implementation could instead fund purchases by reducing a matching long index position.

## Research value

3 + 3 + 2 + 1 — Requiring both schedules prevented a successful timing variant from replacing the failed primary comparison after inspection.

Reproducibility 1/2 — The reported 2025–2026 replays have the same ranking and different quarterly offsets. Drawdown is shown as a positive loss magnitude.

| Schedule | Annual growth | Sharpe | Drawdown |
| --- | --- | --- | --- |
| Single | 3.22% | −0.086 | 9.24% |
| Three staggered | 6.24% | 0.398 | 7.07% |

## Project evidence

- [Year-end checks missed overlapping membership dates](../cases/index-migrations.md)
- [A mid-cap extension lost the original portfolio’s financing offset](../cases/study-hedge-funding-transfer.md)

## Related techniques

- [Preventing a monthly rebalance from trading quarterly positions](../techniques/execution/schedule-ownership.md)
- [Testing a hedge under both gross and net exposure limits](../techniques/portfolio/paired-risk-limits.md)
- [Measuring the funding cost of transferring a hedged strategy](../techniques/portfolio/hedge-funding-transfer.md)
- [Detecting index membership collisions between annual snapshots](../techniques/data/index-migrations.md)
- [Freezing a hypothesis before validation](../techniques/design/frozen-tests.md)

## Related leads

- [Choosing an index hedge over individual stock shorts](choosing-an-index-hedge-over-individual-stock-shorts.md)
- [Stock count and hedge granularity in a small-cap replication](stock-count-and-hedge-granularity-in-a-small-cap-replication.md)
- [Short interest measured in days of trading volume](short-interest-measured-in-days-of-trading-volume.md)
- [Repurchases and net share retirement in stock selection](repurchases-and-net-share-retirement-in-stock-selection.md)

## Sources

- [On the Importance of Measuring Payout Yield: Implications for Empirical Asset Pricing](https://ideas.repec.org/a/bla/jfinan/v62y2007i2p877-915.html)
- [FINRA equity short interest API](https://api.finra.org/data/group/otcMarket/name/equityShortInterest)
- [FINRA information notice on short sale volume data, May 10, 2019](https://www.finra.org/rules-guidance/notices/information-notice-051019)
