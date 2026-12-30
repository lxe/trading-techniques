# Counting sales that consume same-session purchases

To measure intraday round trips under an opening-inventory-first convention, record how much of each sale exceeds the inventory carried into the session. A buy and a sale on the same date can leave the newly bought shares untouched.

At the start of each exchange session, freeze the confirmed opening quantity for each instrument. Process fills in event order. Track cumulative purchases and cumulative sales as positive magnitudes. Use one consistent share scale, adjust opening inventory for any unit conversion and reconcile transfers separately. This procedure assumes long-only inventory and rejects a sale that exceeds available holdings.

```text
before = max(0, sold_so_far - opening_units)
sold_so_far += sale_units
after = max(0, sold_so_far - opening_units)
same_session_units = after - before
```

Require `after <= purchases_so_far` for a valid path. Sum the increments to measure units resold. Count each sale with a positive increment to measure affected executions. If the desired statistic is affected orders or affected sessions, group those executions before counting. A partial fill can turn one order into several execution records.

## The threshold depends on cumulative sales

Begin with 100 shares, buy 20 and sell ten. All ten sold can come from opening inventory. Sell another 95. Cumulative sales reach 105 and five units now come from the same session. Splitting the second sale into 92 and three produces two affected executions while preserving five affected units.

Repeat with sales totaling exactly 100, then one smallest tradable increment more. Compare the count and quantity with an independent lot queue. Use separate tolerances for money and units so a fractional short cannot disappear inside a cash rounding threshold. Track funding restrictions independently. A sale can touch today’s purchases even when they were fully funded by settled cash.

## Research value

2 + 2 + 1 + 1 — Opening inventory changes which same-day sales actually consume new purchases, and splitting a sale changes execution counts.

## Project evidence

- [Using opening quantity to classify same-session resales](../../cases/study-opening-inventory-test.md)

## Related techniques

- [Replaying lot selection across accounting periods](../tax/lot-replay.md)
- [Tracing settled funds through each purchase](../execution/settlement-replay.md)
- [Testing portfolio conservation independently of the execution engine](../simulation/ledger-conservation.md)
