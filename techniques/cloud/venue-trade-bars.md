# Combining venue trade bars with unknown trade order

Two exchange-level minute bars can recover the highest and lowest reported prices and the sum of shares on those venues. They cannot tell which venue printed first or last within the minute. Define how a local simulator approximates those endpoints before comparing it with a consolidated feed.

## Merge only disjoint trade streams

Align the instrument, share basis, regular session and minute end. Reject duplicate venue keys and check that neither input already contains the other's trades. Preserve an observed flag per venue. Empty placeholders must never contribute a zero low.

When both venues report, select open and close from a predetermined preferred venue for the instrument. Use the other venue when only it reports. Combine high by maximum, low by minimum and volume by sum. If neither prints, leave the minute unobserved. Keep a last-trade timestamp separately for any valuation carry.

| Venue | Open | High | Low | Close | Shares |
|---|---:|---:|---:|---:|---:|
| A, preferred | 100.00 | 100.30 | 99.90 | 100.10 | 400 |
| B | 99.98 | 100.24 | 99.85 | 100.20 | 600 |
| Approximation | 100.00 | 100.30 | 99.85 | 100.10 | 1,000 |

A cumulative volume-weighted price built from the merged high, low and close is a bar approximation. If both venues instead supply actual traded dollar value, add those values and divide by combined shares. Averaging the two closes would answer a different question.

## Test endpoint dependence

Delay both venues' first trade until 09:33. At 09:31 and 09:32 the session open must remain unknown even if an offline array already contains the eventual opening price. Then reverse venue priority on a separate replay. In the table, a close-above-100.15 condition changes truth value. Count such decisions while holding extrema and volume fixed. Venue preference should be specified independently of which version better matches historical orders.

## Research value

3 + 2 + 1 + 0 — Venue bars preserve extrema and volume but lose the trade sequence needed to recover the true first and last prints.

## Project evidence

- [Two-venue trade aggregation](../../cases/cloud-venue-trade-bars.md)

## Related techniques

- [Combining venue quotes and depth at a minute boundary](../cloud/venue-book-depth.md)
- [Isolating daily history changes during a minute-feed migration](../cloud/daily-series-substitution.md)
- [Resolving overlapping market feeds with explicit precedence](../data/feed-precedence.md)
