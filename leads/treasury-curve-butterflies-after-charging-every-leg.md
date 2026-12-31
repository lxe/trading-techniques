# Treasury curve butterflies after charging every leg

**Lead R921**

A yield curve that bends unusually far at one maturity might revert even if the overall level of rates continues to move.

## Proposed rule

Use a 63-session reference for the relative position of the ten-year yield between the five- and thirty-year yields. Trade toward the reference with opposite positions in the central maturity and the two outer maturities. Balance dollar sensitivity to a one-basis-point parallel yield move across the two sides.

## Comparison

Hold weights and signal dates fixed across the cost ladder. Check 2011–2014 separately because a profitable later period could conceal losses before it.

## Recorded result

In the 2011–2024 test a 0.5 basis point base cost removed over half of gross Sharpe. Doubling it changed the sign. The first four years alone gave −1.26 Sharpe at double cost.

## Research value

1 + 3 + 2 + 1 — Neutralizing parallel rate moves leaves several legs to trade against a small residual spread.

Reproducibility 1/2 — The cost steps identify where Sharpe crosses zero. Contract quantities, mark prices and trade dates are absent.

| Modeled cost in basis points | Sharpe |
| --- | --- |
| 0 | 1.08 |
| 0.5 | 0.49 |
| 1 | −0.10 |

## Related techniques

- [Following the trend of a Treasury maturity spread](../techniques/signals/curve-spread-trend.md)

## Related leads

- [Treasury curve profits concentrated on quarterly roll dates](treasury-curve-profits-concentrated-on-quarterly-roll-dates.md)
- [Treasury curve carry, trend and curvature](treasury-curve-carry-trend-and-curvature.md)

## Sources

- [CME Group guide to Treasury intermarket spreads and the yield curve](https://www.cmegroup.com/education/courses/understanding-futures-spreads/trading-the-treasury-yield-curve)
- [CME Group guide to calculating the dollar value of a basis point](https://www.cmegroup.com/trading/interest-rates/files/Calculating_the_Dollar_Value_of_a_Basis_Point.pdf)
