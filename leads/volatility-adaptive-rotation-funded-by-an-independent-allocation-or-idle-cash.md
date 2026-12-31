# Volatility-adaptive rotation funded by an independent allocation or idle cash

**Lead W042**

A low-correlation defensive strategy may improve a static blend but occupy the liquid reserves another strategy needs to trade.

## Proposed rule

Rank non-equity funds by momentum using a slower lookback when VIX is low and a shorter one when it is high. Select two funds from Treasuries, credit, inflation-linked bonds, commodities and the dollar. Freeze volatility thresholds and lookbacks before evaluation.

## Comparison

Compare an independently funded allocation with deployment inside the existing Treasury bill reserve. Keep track of exposure displaced by cash limits. Also repeat with another commodity vehicle and with commodities omitted.

## Recorded result

A reserve-funded test reduced portfolio Sharpe by 0.061 to 0.168 across four models despite standalone Sharpe of 0.73 and correlation of 0.02. A related independent 90/10 blend gained 0.050 Sharpe. The underlying configurations differed, so this is not a matched estimate of funding cost.

## Research value

3 + 3 + 2 + 1 — A low return correlation says little about simultaneous demand for cash. The commodity substitution also changed performance during rising rates.

Reproducibility 1/2 — These reported 2022–2024 standalone Sharpe ratios isolate the sensitivity to the available commodity exposure. They do not reproduce the funding comparison.

| Commodity input | Sharpe |
| --- | --- |
| PDBC | 0.11 |
| DBC | 0.44 |
| No commodity fund | −0.15 |

## Related techniques

- [Isolating the value of liquid reserves](../techniques/portfolio/cash-funding.md)

## Related leads

- [Non-equity trend across four asset classes](non-equity-trend-across-four-asset-classes.md)
- [Rotating into the assets least correlated with stocks](rotating-into-the-assets-least-correlated-with-stocks.md)

## Sources

- [VIX and trend following over nine out-of-sample years](https://alphaarchitect.com/vix-trend-following-out-of-sample/)
- [Diversification when stocks and bonds decline together](https://alphaarchitect.com/bonds-seem-to-not-diversify-anymore-now-what/)
