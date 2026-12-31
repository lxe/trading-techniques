# Treasury reinvestment around midquarter coupon payments

**Lead W026B**

Coupon payments near the middle of February, May, August and November may generate demand for Treasury duration outside the usual month-end index reset.

## Proposed rule

Measure TLT and IEF returns around the fifteenth of each of the four months. Use sessions covering calendar days 14 through 17 as the proposed window. Specify how weekends, market closures and shifts in payment dates affect the traded session.

## Comparison

Measure the same days in the other eight months. Compare long and intermediate maturities under common risk sizing. Keep month-end trades unchanged and measure whether the new window adds anything at double costs.

## Recorded result

All eight variants reduced portfolio Sharpe by 0.015 to 0.074. Standalone development Sharpe at double costs ranged from −0.89 to 0.22 and the variants helped in only one to four of nine years.

## Research value

1 + 2 + 1 + 1 — Separating the midmonth cash flow from the month-end reset matters because the events have different economic timing and different recorded outcomes.

## Related techniques

- [Defining event windows in exchange sessions](../techniques/signals/session-calendar.md)

## Related leads

- [Treasury duration demand on the last trading day and the next-day reversal](treasury-duration-demand-on-the-last-trading-day-and-the-next-day-reversal.md)
- [Month-end demand at two Treasury maturities](month-end-demand-at-two-treasury-maturities.md)

## Sources

- [US Treasury auction results and security terms API](https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/auctions_query)
