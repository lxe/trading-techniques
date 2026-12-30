# Time-varying inflation exposure

**Lead L077**

The desirable sign of inflation exposure may depend on whether commodity shocks hurt or help stocks.

## Proposed rule

Proxy daily inflation shocks with DBC return minus IEF return. Using 252 completed sessions estimate each asset’s regression beta to that spread. Multiply by the negative sign of its shock series’ covariance with SPY. On the tenth monthly session buy the highest and sell the lowest third using inverse 60-day volatility.

## Comparison

Compare a constant positive sign and check whether the rotation survives changing stock–bond relationships.

## Recorded result

The estimated inflation regime changed too slowly around transitions. Over twelve years the dynamic fund ranking produced a Sharpe ratio of −0.492 versus +0.179 for the static control. Futures showed the same ordering at −0.307 versus +0.285.

## Research value

2 + 2 + 1 + 1 — The inflation sign estimate lagged regime changes and lost to a static sign in both funds and futures.

## Project evidence

- [Switching inflation sensitivity with a market-based shock proxy](../cases/study-commodity-bond-beta.md)

## Related techniques

- [Switching inflation sensitivity with a market-based shock proxy](../techniques/signals/commodity-bond-beta.md)

## Sources

- [Time-varying inflation risk and stock returns](https://ideas.repec.org/a/eee/jfinec/v136y2020i2p444-470.html)
- [Time-varying inflation risk and stock returns](https://doi.org/10.1016/j.jfineco.2019.09.012)
