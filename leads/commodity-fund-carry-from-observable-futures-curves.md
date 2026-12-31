# Commodity fund carry from observable futures curves

**Lead L096**

The shape of adjacent futures prices may indicate which commodity funds face favorable rolling conditions.

## Proposed rule

Using verified contracts through the prior session, average front minus second price divided by the larger of one and the absolute second price over 21 days. Rank USO, UNG, UGA, CORN and SOYB by corresponding basis. Buy the top two and short the bottom two, or take each basis sign with inverse-volatility sizing.

## Comparison

Compare static shorts and repeat after neutralizing April 2020 returns.

## Recorded result

The basis-sign strategy beat its one-year stale control by 0.661 Sharpe, but the actual net result was only 0.112 at baseline costs and −0.074 at doubled costs. Friction and borrowing consumed 179–337 basis points annually. The cross-sectional version was negative under both assumptions.

## Research value

2 + 2 + 1 + 1 — A large advantage over a stale signal concealed a marginal net result that disappeared at doubled costs.

## Project evidence

- [Commodity curve signal traded through funds](../cases/carry.md)

## Related techniques

- [Keeping futures signals on identifiable contracts](../techniques/data/contract-identity.md)
- [Separating spread, slippage and borrow](../techniques/execution/cost-ladder.md)
- [Testing a futures curve signal through a proxy](../techniques/signals/curve-carry.md)

## Related leads

- [Commodity funds in backwardation and uptrends](commodity-funds-in-backwardation-and-uptrends.md)

## Sources

- [The Fundamentals of Commodity Futures Returns](https://ideas.repec.org/a/oup/revfin/v17y2013i1p35-105.html)
