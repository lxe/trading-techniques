# Inflation-linked bond issuance cycle

**Lead S1361**

Inflation-protected Treasury issuance may create a recurring relative move after removing nominal duration.

## Proposed rule

Hedge TIP or SCHP with its estimated beta to IEF. Short the paired spread on sessions seven through twelve of each month and go long on sessions fourteen through twenty. Test the later window alone as well.

## Comparison

Increase costs from half a basis point to two per leg and include turnover on both sides.

## Recorded result

With a half-basis-point cost per leg, the paired inflation-linked and nominal Treasury trades scored 0.666 Sharpe for TIP and 0.894 for SCHP. Turnover near 80 times capital per year reduced the TIP score to 0.280 at two basis points per leg.

## Research value

2 + 2 + 1 + 1 — Charging both legs of a high-turnover issuance trade cuts the apparent effect sharply.

## Related techniques

- [Defining event windows in exchange sessions](../techniques/signals/session-calendar.md)

## Related leads

- [Two-sided Treasury calendar flow](two-sided-treasury-calendar-flow.md)

## Sources

- [US Treasury auction results and security terms API](https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/auctions_query)
