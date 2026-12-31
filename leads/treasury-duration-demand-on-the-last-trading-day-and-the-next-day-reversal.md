# Treasury duration demand on the last trading day and the next-day reversal

**Lead W003**

A predictable bid for long bonds at a benchmark reset does not imply an equally predictable reversal once the reset is over.

## Proposed rule

Buy TLT at 15:55 Eastern on the penultimate trading day or at 09:35 on the final day. Exit at 15:55 on the final day. Measure a separate short through the same time on the next trading day. Adjust times on abbreviated sessions.

## Comparison

Compare intermediate Treasuries, refunding months and the portfolio’s existing multi-day Treasury trade. Charge the round trip separately on each leg.

## Recorded result

The raw final-day gain persisted in both periods while the next-day movement was near zero. In a replay charging 12 basis points per round trip, the final-day long reached only 0.11 development Sharpe and reduced portfolio Sharpe by 0.024 in the margin model.

## Research value

2 + 3 + 2 + 1 — A tradable endpoint, an already occupied position and a distinct reversal leg each reduce what can be inferred from a positive average event return.

Reproducibility 1/2 — These are recorded raw TLT returns in basis points. A short would earn the opposite sign of the second column of returns before costs.

| Sample | Final day | Following day |
| --- | --- | --- |
| 2008–2014 | +23.8 | +1.2 |
| 2015–2024 | +14.6 | −0.9 |

## Related techniques

- [Separating early-month Treasury supply from month-end demand](../techniques/signals/treasury-flow-cycle.md)

## Related leads

- [Month-end demand at two Treasury maturities](month-end-demand-at-two-treasury-maturities.md)
- [Continuous month-end Treasury sizing](continuous-month-end-treasury-sizing.md)

## Sources

- [Treasury market research and publications](https://kristaschwarz.com/)
- Buying Duration: Index Rebalancing and Price Pressure in Government Bond Markets · `src-ca00c703ced8`
- The Month-End Effect in Treasury Bonds · `src-fbbbc23409ad`
