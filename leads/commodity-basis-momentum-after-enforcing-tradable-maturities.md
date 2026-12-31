# Commodity basis momentum after enforcing tradable maturities

**Lead L232**

Changes in the relative performance of nearby and deferred futures may forecast commodity returns. Selecting the mechanically nearest expiry can instead capture stale contracts approaching delivery.

## Proposed rule

Rank commodity curves by the difference between nearby and deferred momentum over six and twelve months. Trade the front leg. Charge slippage on both sides of every roll as well as ordinary rebalances. Compare ten markets, sixteen markets and a smaller contract set.

## Comparison

Replace calendar ordering with liquid contracts eligible before first notice. Check that the second by volume actually expires later. Drop inverted pairs or swap the two into maturity order. Repeat with whole contracts.

## Recorded result

An initial six-basis-point screen returned 1.04 Sharpe. Median volume in the chosen nearby silver contract was only 17. After enforcing liquidity and maturity order, the earlier years lost heavily. Positive portfolio effects also disappeared without 2022. The original evidence was retired.

## Research value

4 + 3 + 2 + 1 — Contract selection created apparent momentum even after charging for rolls. Maturity order needed a second check after switching to volume rank.

Reproducibility 1/2 — These ranges summarize the revised liquid-contract screens at double costs. They allow period comparisons within the audit, while the original short sample used different contracts and dates.

| Window | Standalone Sharpe |
| --- | --- |
| 2011–2014 | −1.55 to −0.58 |
| 2015–2024 | 0.36 to 0.40 |

## Related techniques

- [Keeping futures signals on identifiable contracts](../techniques/data/contract-identity.md)

## Related leads

- [Asymmetric commodity basis momentum](asymmetric-commodity-basis-momentum.md)
- [Combining commodity basis momentum with curve shape](combining-commodity-basis-momentum-with-curve-shape.md)

## Sources

- [Positive and negative signals in commodity basis momentum](https://alphaarchitect.com/commodity-basis-momentum-positive-signals/)
- [Commodity Strategies Based on Momentum, Term Structure, and Idiosyncratic Volatility](https://doi.org/10.1002/fut.21656)
