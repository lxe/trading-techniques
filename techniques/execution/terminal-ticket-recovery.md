# Recovering fills that disappear from the open-order list

A successful query returning no open orders says nothing about whether a previously working buy filled or expired. Recover the final report for each missing order before releasing reservations or allowing a sale.

## Reconciling an order across a restart

Persist broker order IDs with their instrument, side, order version and cumulative quantity already applied. On reconnect, join the saved list with current open orders. Fetch terminal tickets and dated executions for saved orders absent from the response. Include still-open tickets in the same reconciliation because an intermediate fill callback can also go missing.

For an unchanged order version, subtract the applied cumulative fill from the broker’s cumulative fill. Allocate a positive difference to dated executions once. If the difference is negative, the execution dates are unknown or the reports disagree, suspend dependent orders until the discrepancy is resolved. Never treat cancellation of the remainder as reversal of an execution.

Commit the applied quantity, execution identities and effects on inventory restrictions together. If an authoritative holdings snapshot already includes the purchase, update its restrictions without adding the shares again. Retire the working reservation only after accounting for the fill and confirming the remainder is terminal.

## Three delivery orders

Buy 100 units. Suppress the callback for 40 and deliver a cancellation with a zero fill delta. Recover 40 units from the ticket. Repeat with the order still open and reserve the remaining 60. Finally deliver 40, replay that message without its execution ID and then deliver the remaining 60. With matching cumulative reports the applied total should be 100. Test recovery on both sides of settlement so the restart date never replaces the execution date.

## Research value

2 + 3 + 2 + 1 — A successful empty order query can conceal fills, and replaying a delayed event can count the same units twice.

Reproducibility 1/2 — Follow the three delivery orders and compare applied units with the broker totals.

## Project evidence

- [Missing partial fills and terminal orders after restart](../../cases/study-terminal-ticket-recovery.md)

## Related techniques

- [Restoring unsettled purchase restrictions after a restart](../execution/durable-resale-restrictions.md)
- [Blocking duplicate orders when open orders cannot be read](../execution/broker-query-failure.md)
- [Preventing duplicate orders during delayed callbacks](../execution/partial-fills.md)
