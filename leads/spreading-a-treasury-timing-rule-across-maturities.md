# Spreading a Treasury timing rule across maturities

**Lead L190**

A single long-duration contract may concentrate exposure to one region of the yield curve.

## Proposed rule

Replace the long-bond-only implementation of the Treasury calendar rule with equal risk allocations to five-year, ten-year and long-bond futures. Preserve the timing signal and compare the resulting portfolio correlation.

## Comparison

Check performance in 2006–14 and 2015–24 and repeat with doubled costs. Distinguish a better individual bond result from improvement in the complete portfolio.

## Recorded result

In 2015–24 the three-maturity Treasury allocation produced Sharpe of 1.125 versus 1.023 for long bonds alone. At doubled costs the advantage narrowed to 0.965 versus 0.950.

## Research value

1 + 1 + 1 + 1 — The measured advantage of spreading bond risk across maturities narrows after costs double.

## Related techniques

- [Separating early-month Treasury supply from month-end demand](../techniques/signals/treasury-flow-cycle.md)

## Related leads

- [Treasury calendar trades across futures maturities](treasury-calendar-trades-across-futures-maturities.md)
- [Month-end demand at two Treasury maturities](month-end-demand-at-two-treasury-maturities.md)
