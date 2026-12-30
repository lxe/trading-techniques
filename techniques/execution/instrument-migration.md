# Switching between proxies without doubling exposure

A proxy change affects both signal history and the positions the account still owns. Give the old and new instruments a common exposure key. Keep a separate record of the history conversion and the trading transition so that a successful data switch cannot erase an open position.

## Joining price histories

Choose a time when both instruments have valid observations available to the strategy. Check timestamp skew, market hours and adjustments. To express old prices in new units, multiply the old history by `new_price / old_price` at the overlap. Apply this ratio only to the historical segment and make it available no earlier than the overlap. A missing or stale overlap leaves the join pending. Raw prices used to execute orders retain their own units.

## Sharing the position limit

For two long proxies with equal exposure per dollar, subtract both marked holdings and any working purchases from the common limit. Pending sales release no room until filled. Divide available exposure by the new unit price and round down to a valid lot. Separately check cash and order limits. For contracts or imperfect proxies, specify contract multipliers and the sensitivity per dollar before comparing exposures.

Suppose 500 old units at $40 exhaust a $20,000 limit. The new price is $100. A completed sale of 300 old units leaves $8,000 invested, allowing at most 120 new units. If 80 new units are already on order, that leaves only 40 additional units. A fully rejected exit at the start leaves room for zero.

Persist a migration ID and both sets of order IDs. Restart after the partial sale, replay a duplicate fill and reverse the selected proxy while purchases are still pending. Require the same combined exposure calculation in either direction before permitting a new order.

## Research value

1 + 2 + 1 + 1 — A substitute can reverse exposure or introduce a different path dependence.

## Project evidence

- [Out-of-order fills and incomplete restoration](../../cases/callbacks.md)
- [Recovery of inverse positions and intraday history](../../cases/restart.md)

## Related techniques

- [Tracking independent strategies in a netted account](../execution/symbol-ownership.md)
- [Testing history queries at the decision clock](../data/history-boundary.md)
