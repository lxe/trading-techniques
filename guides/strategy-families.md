# Strategy families and research decisions

A research lead describes a trading rule and the comparison that gave it meaning. The examples below group rules that share inputs or a trading idea. Each account model, cost assumption and date window belongs to the comparison where it was used. Some later years influenced subsequent revisions, so the records do not establish performance on unseen data.

## Treasury carry and the cost of a larger position

The [original rule](../leads/combining-treasury-futures-carry-with-bond-trend-signals.md) combined the spread between two long-bond futures with a price trend. Both the choice of contract and the amount of risk mattered. In the [ultra-long version](../leads/extending-bond-carry-to-ultra-long-treasury-contracts.md), the second contract failed a liquidity screen on 2,563 of 4,320 dates. The spread could be calculated more often than it could be used.

[Increasing the volatility target](../leads/increasing-bond-carry-within-a-fixed-reserve-budget.md) from 2.5% to 4.5% improved all twelve development comparisons when funding stayed inside the original allocation. Drawing from the entire portfolio changed which other positions could be held. In a later review the larger target lost all eight account-by-year comparisons. The next revision restored 2.5% and kept a separate [correction to the hedge limit](../techniques/portfolio/paired-risk-limits.md). That distinction explains how an earlier release can contain a useful fix and a rejected sizing change.

## Four stock ranks and two short-volume denominators

One large-cap selection rule combined [net share retirement](../leads/repurchases-and-net-share-retirement-in-stock-selection.md), [short volume on rising days](../leads/off-exchange-short-volume-restricted-to-rising-stock-days.md), [filing speed](../leads/filing-speed-relative-to-the-reporting-period.md) and [days to cover](../leads/short-interest-measured-in-days-of-trading-volume.md). The researchers compared [averaging ranks before selection with pooling separate portfolios](../leads/combining-stock-ranks-before-or-after-selection.md). Separate selection performed worse under both hedge implementations in that study.

Two proposed signals sound similar enough to confuse in a data pipeline. The first divides non-exempt short sales by all reported off-exchange shares. The [second](../leads/off-exchange-volume-share-with-split-consistent-denominators.md) divides all off-exchange shares by total consolidated shares. In the latter calculation an adjusted denominator was about forty times the raw share count on one historical date. The discrepancy invalidated that input. It said nothing about whether the corrected rule could predict returns.

## Transferring a stock portfolio between indexes

The [mid-cap study](../leads/quarterly-timing-risk-in-a-hedged-mid-cap-stock-portfolio.md) required two schedules to clear the same minimum Sharpe ratio. One quarterly rebalance returned −0.086 and three staggered groups returned 0.398. The second result could not rescue the failed joint requirement. The mid-cap hedge also [lost a financing offset](../techniques/portfolio/hedge-funding-transfer.md) because the original portfolio already held a different index.

The [small-cap study](../leads/stock-count-and-hedge-granularity-in-a-small-cap-replication.md) missed its threshold by 0.016 with 50 stocks. A later 75-stock calculation cleared the threshold. That observation stayed separate from the original decision because the number of stocks changed after the result was seen. Both studies depended on [historical index membership](../techniques/data/index-migrations.md). A year-end membership file misses transfers during the year.

## Volatility estimators and position size

[Downside-only crypto sizing](../leads/downside-only-crypto-volatility-sizing.md) appeared to improve standalone Sharpe from 1.44 to 1.57. At equal realized volatility, the comparison favored the symmetric estimate, 1.63 to 1.53. The risk target changed what the comparison measured.

[Range-based equity sizing](../leads/volatility-targeting-with-ranges-and-overnight-gaps.md) missed overnight price jumps. Including the gap reduced the loss relative to the original strategy. The corrected estimator still trailed the close-to-close version under double costs across all four configurations. A more complete measure of price variation can produce a less useful position size.

## Index announcements and the direction of the trade

[Shorting additions](../leads/shorting-index-additions-after-an-unusually-strong-run-up.md) after a large run-up improved the development result in both exposure settings at three cost levels. Every comparison reversed in 2025–2026. [Buying discretionary deletions](../leads/long-horizon-rebounds-after-discretionary-index-deletions.md) used a different population, a waiting period and holding periods of one to three years. Its sample included only surviving removals. Combining the two studies under a single index effect would hide both the reversal and the selection problem.

## Weekend signals and Monday exposure

[Following Bitcoin’s weekend direction](../leads/bitcoin-weekend-direction-and-monday-returns.md) produced a Sharpe ratio of 0.629 across 470 weeks. An unconditional Monday long scored 0.880. A [separate study](../leads/weekend-bitcoin-returns-as-a-monday-equity-signal.md) asked whether the weekend move predicted the Monday session in equity funds. The screen reported a correlation of −0.025. The two leads share a predictor, but their traded instruments and return windows differ.

See [how to reconcile renamed proposals](../techniques/design/hypothesis-identity.md) and [how the library distinguishes recorded results from reproducible checks](reproducibility.md).
