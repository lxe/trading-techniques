# Testing that later prices cannot change submitted orders

Test whether a strategy sizes an order with information that arrives only at execution. Choose a decision that submits a nonzero order before the first eligible fill event. Record the simulation timestamp and sequence of both events, since two events in the same minute may see different information.

1. Run the original fixture through the fill. Capture the submitted symbol, quantity, order type, price limits and decision time.
2. Replay to the submission boundary with the later feed hidden. Stop before end-of-data liquidation or cleanup. The order and all earlier decisions must match.
3. Restore the full horizon, perturb only the later execution reference and rebuild any derived input caches. Compare the same prefix again. Confirm the changed price actually reaches the fill model.

## A price change after submission

Suppose the 10:00 mark is $25 and a $2,500 allocation requests 100 shares. In a fixture without fees or tick rounding, the first eligible price at 10:01 is $25.10. Raising that price by 2% to $25.602 raises the purchase cost from $2,510 to $2,560.20. The submitted quantity remains 100.

With $2,540 available, the second path may legitimately reject or reduce the fill under its funding rule. Test the price change with abundant cash first so a rejection cannot conceal an unused input. Vary the later bid, ask and trade independently if the reference is uncertain.

Repeat at an exit and at the last tradable event of a session. A different execution can change later holdings and decisions. Limit the invariance assertion to the prefix ending at submission.

## Opening auctions and session deadlines

For a volume filter, replay the first minute with and without the opening auction print. Compare the decision against a version that consistently excludes the opening minute from both the observation and its historical baseline. A feed that changes auction coverage halfway through the sample can make ordinary volume look exceptional.

When an ETF supplies the signal and a future supplies the fill, use both session calendars. If the rule requires a five-minute exit buffer on both instruments, count back from the earlier close. Move just one venue’s close forward in a short-session fixture and check when the exit was submitted.

For a stop triggered inside a minute, compare the first eligible one-second quote after the trigger with the minute approximation. Move the bid or ask through the stop while keeping the minute close fixed. This reveals which spread and delay the model actually charged.

## Research value

3 + 3 + 2 + 1 — Perturb only the future fill and require the fill to change while the submitted quantity stays fixed. This catches lookahead even when the account balances.

## Project evidence

- [Simulator causality and implementation equivalence](../../cases/runtime.md)
- [Overnight shock continuation](../../cases/overnight.md)
- [Options expiration drift](../../cases/calendar.md)

## Related techniques

- [Testing history queries at the decision clock](../data/history-boundary.md)
- [Checking accelerated simulation against a reference](../simulation/differential-replay.md)
- [Converting bar-start timestamps to a common completion clock](../data/bar-label-normalization.md)
- [Precomputing a feature panel for pre-close decisions](../simulation/causal-feature-panel.md)
- [Auditing a historical feed against an overlapping reference month](../data/overlap-feed-audit.md)
- [Packing fixed decision and fill snapshots for repeated simulations](../simulation/packed-market-replay.md)
- [Selecting a fill reference for normal, locked and missing quotes](../execution/quote-side-reference.md)
- [Separating signal sampling times from execution latency](../validation/decision-clock-shifts.md)
