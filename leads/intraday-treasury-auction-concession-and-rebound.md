# Intraday Treasury auction concession and rebound

**Lead S1330**

Dealers may sell before bids clear and buy back exposure immediately afterward.

## Proposed rule

Use minute observations of ten-year Treasury futures around the scheduled 13:00 Eastern auction. Evaluate the short position before clearance separately from the long rebound after clearance. Keep this intraday test distinct from a multi-day inventory unwind.

## Comparison

Include the half-basis-point cost scenario and require each leg to survive independently.

## Recorded result

At half a basis point of cost the short before auction clearance produced a net Sharpe ratio of 0.17. The post-auction intraday rebound trades instead scored −1.49 to −1.71.

## Research value

2 + 2 + 1 + 1 — Separating the auction legs uncovers a large post-clearance loss masked by the concession story.

## Related techniques

- [Testing Treasury returns after an auction clears](../techniques/signals/post-auction-relief.md)

## Related leads

- [Treasury auction windows without overlapping signals](treasury-auction-windows-without-overlapping-signals.md)
- [Post-auction Treasury inventory relief](post-auction-treasury-inventory-relief.md)

## Sources

- [Intraday Price Pressure and Order Flow Around U.S. Treasury Auctions](https://www.newyorkfed.org/research/staff_reports/sr1188)
- [US Treasury auction results and security terms API](https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/auctions_query)
