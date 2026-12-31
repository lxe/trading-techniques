# Combining commodity basis momentum with curve shape

**Lead L042**

Recent relative contract returns and persistent backwardation may convey complementary information.

## Proposed rule

Monthly, compare front-minus-second compounded returns over 126 and 252 sessions with their equal standardized blend. Combine the sign of annual basis momentum equally with the sign of mean log front-to-second price ratio over 252 days. Scale by volatility and cap each commodity at 25%.

## Comparison

Test front and deferred execution, five micro-contract markets and ETF proxies. Compare continuous ranks and a third price-momentum input.

## Recorded result

At three basis points over 2016–2026, combining six- and twelve-month signals reduced maximum drawdown from 23.27% to 16.01%. Sharpe changed little, from 0.862 to 0.858.

## Research value

2 + 2 + 1 + 1 — The two-horizon blend cut drawdown by seven points while leaving Sharpe almost unchanged.

## Related leads

- [Asymmetric commodity basis momentum](asymmetric-commodity-basis-momentum.md)
- [Commodity basis momentum after enforcing tradable maturities](commodity-basis-momentum-after-enforcing-tradable-maturities.md)

## Sources

- A Comprehensive Appraisal of Style-Integration Methods · `src-16c1c1141d80`
- [Commodity Strategies Based on Momentum, Term Structure, and Idiosyncratic Volatility](https://doi.org/10.1002/fut.21656)
- [An Anatomy of Commodity Futures Risk Premia](https://ideas.repec.org/a/bla/jfinan/v69y2014i1p453-482.html)
