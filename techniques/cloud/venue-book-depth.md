# Combining venue quotes and depth at a minute boundary

A local book assembled from several venue snapshots needs a price and displayed quantity on each side. Only venues quoting the winning price contribute depth there. Coverage is limited to the included venues and the sampling clock.

## Build a strict two-sided snapshot

At each minute boundary, select at most one eligible snapshot per venue and instrument. Check observation time, arrival time, age, share units and positive size. In this strict model, discard a venue snapshot unless its bid is positive and below its ask. Compare prices in common integer ticks to avoid floating-point errors on ties.

```text
bid = maximum eligible bid
ask = minimum eligible ask
bid_size = sum of sizes from venues bidding at bid
ask_size = sum of sizes from venues offering at ask
```

No eligible venue means missing depth. Reject the merged pair if the bid equals or exceeds the ask under this model. Track locks and crosses separately. Even locally valid books can produce a cross when timestamps differ.

| Venue | Bid | Bid shares | Ask | Ask shares |
|---|---:|---:|---:|---:|
| A | 50.00 | 120 | 50.04 | 200 |
| B | 50.00 | 80 | 50.03 | 60 |

The merged bid has 200 shares at $50.00. Only 60 shares are displayed at the best ask of $50.03. A 100-share simulated purchase needs a rule for the remaining 40. A snapshot alone cannot guarantee any fill or reveal queue priority.

## Keep quote age separate from fill eligibility

A strategy evaluating every half hour may need the timestamp of a valid quote observed one minute earlier. Preserve it for age checks. If fills require a fresh pair at the current boundary, keep an order pending until a valid observation or its expiry. Record the number of deferred orders, their waiting times and expired quantities. Repeat after moving eligibility one minute later while keeping any built-in queue delay intact.

## Research value

2 + 2 + 1 + 0 — Pooling all displayed sizes exaggerates executable depth and conceals missing prices at the fill boundary.

## Project evidence

- [Two-venue best prices and tied sizes](../../cases/cloud-venue-book-depth.md)

## Related techniques

- [Combining venue trade bars with unknown trade order](../cloud/venue-trade-bars.md)
- [Selecting a fill reference for normal, locked and missing quotes](../execution/quote-side-reference.md)
- [Preventing duplicate orders during delayed callbacks](../execution/partial-fills.md)
