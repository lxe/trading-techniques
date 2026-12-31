# Testing a hedge under both gross and net exposure limits

A protective limit can increase directional risk when it admits the stock purchase but blocks the hedge. Net and gross exposure answer different questions. Check both at the point where each order can still be rejected.

## A one-sided fill

A portfolio with 80 units of gross exposure and 10 units of net equity plans to add 20 units of stocks and short 20 units of an index. Assume unit equity betas. The finished portfolio has 120 gross and 10 net. A gross limit of 110 prevents completion. Executing the long side first also takes net equity to 30, which breaches a separate limit of 25.

Reserve capacity for the pair before submitting either leg. If both limits apply throughout execution, test the reachable states for either fill order, partial quantities, delayed cancellation and broker rejection. Scaling the pair to 15 units per leg satisfies both limits in this example. Real contracts can require a smaller position after lot rounding, or no trade at all.

## A regime switch with existing positions

Replay a risk reduction between entry and the next hedge adjustment. Reprice both legs, recompute the hedge ratio and test whether a new gross ceiling prevents replacing an expiring contract. An allowance for an active pair must expire when it closes. Check that another strategy cannot spend the reserved capacity.

If the broker cannot guarantee simultaneous fills, define how to cancel a remainder or reduce the filled side after rejection. A matched target on the final report does not establish that any admissible path reached it.

## Research value

3 + 3 + 2 + 0 — Two independently reasonable limits can block the corrective leg of a hedge even when the final net target is safe.

## Project evidence

- [A bond allocation was reversed while a hedge correction survived](../../cases/study-component-rollback.md)
- [A fixed crisis limit blocked a protective hedge](../../cases/study-paired-risk-limits.md)

## Related techniques

- [Checking whether an idle strategy changes another strategy’s buying power](../portfolio/idle-headroom.md)
- [Bounding exposure when pending orders fill independently](../execution/pending-exposure.md)
- [Applying exposure limits after all portfolio adjustments](../portfolio/post-blend-risk-cap.md)
