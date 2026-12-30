# Ranking and neutralizing each component’s best days

Measure how much a performance claim depends on a few unusually profitable sessions. Keep the calendar and the subsequent recorded returns intact. This diagnostic asks what compounding would look like without those gains. Simulating a missed entry requires a separate order replay.

## Freeze the ranking and replacement

Choose the number k of positive days to neutralize and the replacement return, either zero or that day’s cash benchmark. Use net returns after costs. If replacing with cash, rank by return above cash and require a positive difference. Break ties by earlier date. If fewer than k days qualify, report the actual count. Missing observations require investigation before ranking.

Run two comparisons on the original return series.

- Rank total portfolio days and replace the entire return on those dates.
- Rank each component’s own days independently. For a component with beginning weight w and standalone return r, subtract `w × (r − replacement)` from the portfolio return on its selected days, leaving other contributions unchanged. If inputs are already contributions, do not weight them twice. Reconcile their sum plus financing and other residuals to the portfolio before editing.

Suppose equally weighted components earn +8% and −6% on Monday and both earn +2% on Tuesday. The best portfolio day is Tuesday. Neutralizing only the first component’s best day at zero instead changes Monday’s portfolio return from +1% to −3%.

## Rebuild wealth and recoveries

Compound the modified daily returns from the same initial balance. Track the running peak including the initial balance, maximum percentage loss from peak and sessions until the peak is regained. Mark unfinished recoveries at the end of the sample. Recompute excess-return Sharpe using the original benchmark dates.

For returns above −100%, the change in terminal log wealth must equal the sum of changed daily log growth terms. Report signed differences in place of a share of growth when the original total is near zero or negative.

## Research value

0 + 2 + 0 + 1 — A quick concentration check can expose dependence on a few extreme sessions.

## Method reference

- [A repository of 470 trading ideas, including rejected strategies](https://www.reddit.com/r/algotrading/comments/1yvwxif/)
- [Hourly long-only ETH backtest, 2016–2026](https://www.reddit.com/r/algotrading/comments/1yb86lu/)

## Project evidence

- [Ranking and neutralizing each component’s best days](../../cases/study-best-day-deletion.md)

## Related techniques

- [Measuring dependence on a single crisis](../validation/event-concentration.md)
- [Testing a new strategy in a shared account](../portfolio/marginal-contribution.md)
