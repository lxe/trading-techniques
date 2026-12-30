# Replaying missed entries and clustered data outages

Measure how operational failures propagate through the account. Missing an entry can free cash for a later trade, change exposure and alter the subsequent order sequence. Replay the simulator from the same starting state for every failure scenario.

## Define the failure boundary

| Scenario | What to suppress | State that continues |
|---|---|---|
| Single missed submission | A selected entry attempt before broker acceptance | Other orders, protective exits and the normal retry logic |
| Missed opportunity | All entry attempts for the same frozen signal until its expiry | Unrelated signals and risk controls |
| Data outage | Delivery of one feed during a specified interval | Exchange events, broker fills and available independent feeds |
| Submission outage | Requests crossing the failed channel during the interval | Existing broker orders unless the venue cancels them |

For a data outage, maintain an independent market path for valuation and broker execution. Specify whether delayed records arrive on recovery or are permanently lost. Retain their actual simulated delivery times. Reconcile open orders and holdings before recovery submits replacements.

## Make omissions reproducible

First record eligible entry events with stable keys containing component, instrument, scheduled time, side and signal ID. Add attempt number for single-request failures. Sample baseline keys without replacement using a recorded seed. Replaying by array index can suppress the wrong trade as soon as the order sequence changes.

For example, ten keys out of 200 request a 5% omission rate. Report how many of those keys were actually reached, which retries succeeded and which newly admitted trades used the released cash. Compare with an outage of similar scale clustered near the open. Removing the three most profitable historical entries is a separate hindsight stress, not a random outage estimate.

An empty mask must reproduce every baseline fill. A dropped request must create no broker fill, fee or persistent reservation. Record time to recovery, missed exits, residual positions and the distribution of losses across seeds.

## Research value

2 + 2 + 1 + 0 — Clustered outages exercise recovery paths that independent missed fills rarely reach.

## Method reference

- [Hourly long-only ETH backtest, 2016–2026](https://www.reddit.com/r/algotrading/comments/1yb86lu/)
- [Lessons from developing and deploying a trading system over four years](https://www.reddit.com/r/algotrading/comments/1qklj4o/)
- [Questions and answers on operating an algorithmic trading system](https://www.reddit.com/r/algotrading/comments/1y038ek/)

## Project evidence

- [Replaying missed entries and clustered data outages](../../cases/study-outage-injection.md)

## Related techniques

- [Counting decisions a rule actually changes](../design/intervention-counts.md)
- [Rebuilding rolling indicators and pending risk state](../simulation/restart-state.md)
