# Treasury auction windows without overlapping signals

**Lead S5134**

Dealers preparing to absorb government bond issuance may create temporary pressure around scheduled auctions.

## Proposed rule

Use the official ten- and thirty-year Treasury auction calendar. Map the events to IEF and TLT and compare six nonoverlapping event-window variants so one issuance period cannot be counted twice.

## Comparison

Invert the directions and compare both standalone and combined results. The original variants were negative and lost to the inverted control.

## Recorded result

The six Treasury auction schedules delivered standalone Sharpe of −0.39 to −0.14. Portfolio Sharpe fell by 0.031–0.064, while reversing the direction produced a positive standalone result.

## Research value

1 + 2 + 1 + 1 — Removing overlap makes the reversed auction trade informative, though the six exact windows remain open.

## Related techniques

- [Testing Treasury returns after an auction clears](../techniques/signals/post-auction-relief.md)

## Related leads

- [Intraday Treasury auction concession and rebound](intraday-treasury-auction-concession-and-rebound.md)
- [Post-auction Treasury inventory relief](post-auction-treasury-inventory-relief.md)

## Sources

- [US Treasury auction results and security terms API](https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/auctions_query)
