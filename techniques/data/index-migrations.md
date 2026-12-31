# Detecting index membership collisions between annual snapshots

Two strategies that trade different indices can still select the same security. A constituent moving between indices might appear on both lists on the transfer date. Even if the lists agree on that date, a portfolio can still hold a stock selected under its old membership.

## Reconstruct the effective dates

Start with a dated constituent list and work backwards through complete batches of additions and removals. For a change effective before Monday’s open, undo the additions and restore the removals to recover the previous session. A date cell in a change table may span several rows. Expand it before grouping. Check a reconstruction against independent fund holdings at the holdings date. The filing date determines when a researcher could have used that report.

Keep announcement, effective and observed times separate. Resolve ticker changes to a stable security identifier. If only tickers are available, flag uncertain matches and report the comparison as a symbol audit. Convert all ranges to a common endpoint convention before testing intersections.

## Check the trading schedule

Suppose stock A leaves the large-cap list on Monday. The old file ends Monday inclusive and the new file starts Monday inclusive. An audit in December sees no overlap. A Monday decision sees two eligible copies. Moving the historical end back one day without checking the provider’s convention can erase genuine exposure.

At each decision, compute the raw membership sets before liquidity and signal filters. If the mandate gives priority to large, then mid, then small companies, keep the large set, subtract it from the mid set and subtract both higher-priority sets from the small set. Count each rejected symbol once per date. Record which set claimed it. If the mandate gives no priority, quarantine unresolved collisions.

Reconcile selected names again against actual holdings and working orders. A quarterly strategy might still own A after a monthly strategy becomes eligible to buy it. Changing eligibility cannot retroactively close a position.

## Research value

2 + 3 + 2 + 1 — A clean December comparison can hide both transfer-day duplicates and positions held across a change of membership.

Reproducibility 1/2 — Compare the counts for shared symbols, overlapping dates and year-end observations. The original index histories are outside this collection.

## Project evidence

- [Year-end checks missed overlapping membership dates](../../cases/index-migrations.md)

## Related techniques

- [Handling incomplete universe histories](../data/universe-quorum.md)
- [Resolving overlapping market feeds](../data/feed-precedence.md)
- [Tracking ownership across strategies](../execution/symbol-ownership.md)
