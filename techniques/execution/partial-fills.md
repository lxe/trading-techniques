# Preventing duplicate orders during delayed callbacks

A broker may accept an order before the simulator receives its ticket, and a ticket may show an execution before the holdings snapshot includes it. Prevent duplicate orders by reserving the requested shares before submission and reconciling each independent source of updates against one order record.

## Order state and recovery

1. Persist a client order ID, instrument, signed request, intent and submission sequence before dispatch. A synchronous callback can arrive inside the submission call. Bind the returned broker ID to this record even if a callback already advanced it.
2. Record each execution once by venue and execution ID. For a feed reporting cumulative quantities, apply only the increase in the absolute total for that order, with the sign of the request. Ignore older sequence numbers. Route explicit corrections or busts through a reversal and rebuild affected balances.
3. Treat a ticket’s cumulative amount as a cross-check against itemized executions. If it leads the execution stream, reserve the difference until detailed fills arrive. Never add both reports as separate fills.
4. A cancel request leaves the unfilled remainder working. On a confirmed cancellation, reconcile its final executed quantity with recent trades and holdings before replacing the residual.

## A snapshot that trails a sale

Suppose a position of 120 shares has one outstanding sell order for 120. The broker reports cumulative quantities of 30, 30 and 75. The fill increments are −30, 0 and −45. A snapshot covering only the first fill shows 90 held. With a reliable sequence boundary, subtract the 45 sold since that snapshot, leaving 45 held and 45 still working. No additional sale is needed. Cancel the remaining 45 successfully and the new order to reach zero becomes −45.

If snapshot coverage is unknown, request a consistent history before sizing the replacement. A timeout alone says nothing about acceptance. In a recovery test, accept the first sale but withhold both ticket and visibility through multiple retry intervals. Require a single submission until reconciliation. Repeat with confirmed rejection and check that the residual can be retried.

## Research value

2 + 3 + 1 + 1 — Delayed tickets and stale positions can produce a second order for shares already sold.

Reproducibility 2/2 — Run `python3 examples/execution/benchmark.py demo` and inspect `fill_lag`. It compares a defect and its repair on synthetic events.

## Project evidence

- [Out-of-order fills and incomplete restoration](../../cases/callbacks.md)
- [Recovery of inverse positions and intraday history](../../cases/restart.md)

## Related techniques

- [Tracking independent strategies in a netted account](../execution/symbol-ownership.md)
- [Computing funding trims on planned positions](../execution/projected-holdings.md)
- [Rebasing open orders and cumulative fills across a split](../execution/split-open-orders.md)
