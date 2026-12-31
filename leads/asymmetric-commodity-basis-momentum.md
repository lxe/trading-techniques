# Asymmetric commodity basis momentum

**Lead L021**

A front contract outperforming its deferred neighbor may indicate persistent scarcity.

## Proposed rule

At month-end subtract the second contract’s compounded 12-month return from the first contract’s across ten commodities. Next session hold only positive scores, weight inversely to 20-day volatility and cap each at 25%. Park unused capital in BIL.

## Comparison

Compare with a sector-capped long top-three and short bottom-three portfolio using a 20% rank buffer. Charge 1.5–2 ticks.

## Recorded result

The 2015–2026 test on liquid contracts with delivery safeguards returned 3.39% annual growth, 0.049 Sharpe and 34.2% drawdown. Check the liquidity of the selected contract on every roll date.

## Research value

1 + 2 + 1 + 1 — The delivery-aware screen left near-zero Sharpe, making roll-date liquidity worth checking before refining the signal.

## Related leads

- [Combining commodity basis momentum with curve shape](combining-commodity-basis-momentum-with-curve-shape.md)
- [Commodity basis momentum after enforcing tradable maturities](commodity-basis-momentum-after-enforcing-tradable-maturities.md)

## Sources

- Basis-Momentum · `src-b58d5b65d0e1`
- [Positive and negative signals in commodity basis momentum](https://alphaarchitect.com/commodity-basis-momentum-positive-signals/)
