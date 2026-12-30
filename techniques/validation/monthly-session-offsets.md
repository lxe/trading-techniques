# Monthly rebalance sensitivity to exchange session offsets

Test whether a monthly strategy depends on a fortunate rebalance date. Move the rebalance within each month while preserving the test start, warmup, initial holdings, strategy rules and cost model.

## Schedule by exchange session

For each calendar month construct the ordered list of regular sessions on the strategy’s reference exchange. Choose a zero-based offset k and a local decision time. Count early closes as sessions and declare what happens if the checkpoint falls after that close. A simple policy skips an unavailable checkpoint or an offset beyond the month’s last session, recording the reason without spilling into the next month.

If Tuesday opens the month after a Monday holiday, offsets zero and two select Tuesday and Thursday. A Wednesday closure pushes the latter to Friday. Compute dates from the full calendar even when the test begins midmonth.

Before the target date, let holdings drift and keep protective exits active. An initially empty portfolio stays in cash until the first eligible decision. Do not resubmit old target weights each day. Track pending, accepted, failed and skipped months explicitly. A retry after an incomplete data request must use its actual decision time and must not duplicate an accepted rebalance.

## Separate selection drift from execution timing

Run one branch that recalculates universe, ranks and targets on the shifted date. In a second branch, freeze the original selection and target weights, then defer execution to the same shifted date. Use the same sizing and affordability rules at release. Earnings published after Tuesday’s close can change Thursday’s reranked basket but cannot enter Tuesday’s frozen selection.

Check the first three intended and actual dates at every offset and enforce at most one accepted selection per month. Compare membership overlap, turnover, missed months and annual results over common dates. Include all offsets and show the worst deterioration relative to offset zero.

## Research value

1 + 2 + 0 + 1 — Offset tests expose a calendar effect tied to one rebalance convention.

## Method reference

- [A repository of 470 trading ideas, including rejected strategies](https://www.reddit.com/r/algotrading/comments/1yvwxif/)

## Project evidence

- [Monthly rebalance sensitivity to exchange session offsets](../../cases/study-monthly-session-offsets.md)

## Related techniques

- [Defining event windows in exchange sessions](../signals/session-calendar.md)
- [Testing a neighborhood around a cutoff](../validation/threshold-neighborhood.md)
