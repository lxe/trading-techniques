# Reconciling a session after its last trading decision

A strategy’s last decision is a poor substitute for a closing account statement. Separate the last submission time, the exchange’s actual closing boundary and the time when the simulator has enough reports to finalize that session.

## Two clocks in the event journal

Keep both the effective time of a trade or market observation and the time the strategy receives it. Apply reports to trading decisions in receipt order. For a closing statement, group executions by their effective session, then reconcile quantities and cash before marking positions with that session’s eligible closing prices.

A preliminary record should identify the latest execution sequence, unresolved orders and missing official marks. When an execution report arrives late, issue a versioned correction to the affected statement and any dependent performance series. A corrected statement cannot become an input to an earlier trading decision. Carry overnight working orders separately from actual overnight positions.

## A late fill at year-end

Assume $100,000 cash, no other holdings and zero fees. At 15:55 Eastern submit a purchase of 960 reserve shares at $100. It fills at 15:59, but the report arrives at 16:01. The official close is $99.90.

| Value at the regular close | Calculation |
|---|---|
| Cash after execution | $100,000 − $96,000 = $4,000 |
| Position at the close | 960 × $99.90 = $95,904 |
| Closing equity | $99,904 |

Require the final daily and annual statements to include the $96 loss. Move the execution itself into the next session, keeping the request unchanged. The original statement should then retain $100,000 cash and show a working order if it remained valid overnight.

Use the exchange calendar for shortened sessions. Remove the closing observation in a third run. If a reporting policy allows an estimated mark, label the price and its age explicitly. Exclude it from any indicator requiring a confirmed close. Record minimum cash and maximum exposure throughout the day as well, since even a correct final statement can conceal temporary violations.

## Research value

2 + 2 + 1 + 1 — Separating the decision cutoff from the accounting close prevents late fills and final marks from disappearing at year-end.

Reproducibility 2/2 — Run `python3 examples/execution/benchmark.py demo` and inspect `close_book`. It compares a defect and its repair on synthetic events.

## Project evidence

- [Out-of-order fills and incomplete restoration](../../cases/callbacks.md)
- [Net positions and risk-reducing orders](../../cases/orders.md)

## Related techniques

- [Testing portfolio conservation independently of the execution engine](../simulation/ledger-conservation.md)
- [Converting bar-start timestamps to a common completion clock](../data/bar-label-normalization.md)
- [Testing history queries at the decision clock](../data/history-boundary.md)
