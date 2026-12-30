# Risk-balanced non-equity futures trends

**Lead L082**

Currency, rates and commodity trends may diversify equities if correlated exposures are limited.

## Proposed rule

Normalize 63-, 126- and 252-session returns by 60-day annual volatility floored at 3% and scaled to each horizon. Apply tanh to their mean divided by 1.5. Give each asset class one third and inverse-volatility weight its signals. On Fridays scale toward 6% portfolio risk from the last 126 days, with a 15% rebalance band.

## Comparison

Compare the same risk allocation with all signs positive. Check margin and turnover.

## Recorded result

The non-equity trend portfolio showed pockets of strength in 2015–2016 and 2020–2023. The futures version scored 0.242 excess-return Sharpe and the roll-adjusted variant 0.448, but every paired 95% interval against the controls or shifted signal included zero.

## Research value

1 + 2 + 1 + 1 — Roll adjustment improved the trend estimate, but paired comparisons still could not distinguish it from controls.

## Sources

- [Tail Protection for Long Investors: Trend Convexity at Work](https://arxiv.org/abs/1607.02410)
- [Time Series Momentum](https://ideas.repec.org/a/eee/jfinec/v104y2012i2p228-250.html)
