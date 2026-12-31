# Volatility futures calendar spreads after paying for rolls

**Lead W005**

Relative prices across volatility maturities might offer a trade with less directional exposure than an outright short.

## Proposed rule

Number VIX futures by increasing time to expiry. Buy one unit of the second contract and short a fitted quantity of the first. Estimate the hedge as the historical covariance of the two daily price changes divided by the variance of the first. Freeze the estimation window and use only completed observations. Stand aside when the first price exceeds the second or the VIX exceeds 25.

Repeat with the second and fifth contracts. For a separate curvature trade, use weights of +1, −2 and +1 across months one, two and three or two, four and six. Zero net contracts need not mean zero exposure to volatility shocks.

## Comparison

The wider screen also compared months two and four, and four and seven. Contrast equal and fitted hedge sizes, then book changes on each held contract and explicitly close and replace expiring legs. Compare static spreads, direction switches and curvature trades. Charge the entire roll at executable prices. Inspect February 2018 separately.

## Recorded result

All 24 contract-level tests failed the screen. In the fourth versus seventh month spread, gross Sharpe of 0.64 turned into −1.02 after ordinary roll costs. A separate volatility-balanced study found losses across ten spreads.

## Research value

2 + 2 + 1 + 1 — Rolling two legs eliminated the strongest apparent gain even far from the front contract.

## Related techniques

- [Keeping futures signals on identifiable contracts](../techniques/data/contract-identity.md)

## Related leads

- [Short and medium volatility futures pairing](short-and-medium-volatility-futures-pairing.md)
- [Selling volatility in an upward-sloping futures curve](selling-volatility-in-an-upward-sloping-futures-curve.md)

## Sources

- [The VIX Futures Basis: Evidence and Trading Strategies](https://doi.org/10.3905/jod.2014.21.3.054)
- [Cboe historical futures market statistics](https://www.cboe.com/us/futures/market_statistics/historical_data)
- [Cboe VIX futures contract history for the 2014-01-22 expiration](https://cdn.cboe.com/data/us/futures/market_statistics/historical_data/VX/VX_2014-01-22.csv)
- [Cboe VIX futures contract history for the 2024-01-17 expiration](https://cdn.cboe.com/data/us/futures/market_statistics/historical_data/VX/VX_2024-01-17.csv)
- [Quantpedia strategy using the VIX futures term structure](https://quantpedia.com/strategies/exploiting-term-structure-of-vix-futures/)
- [Cboe VIX futures contract history for the 2020-03-18 expiration](https://cdn.cboe.com/data/us/futures/market_statistics/historical_data/VX/VX_2020-03-18.csv)
