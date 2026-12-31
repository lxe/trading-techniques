# Opening direction as a predictor of the final trading minutes

**Lead W064**

A move between the previous close and 10:00 Eastern might persist into the final half hour after a long interval without exposure.

## Proposed rule

Measure the signed price change from the prior close to 10:00, including the overnight gap. Require its magnitude to exceed 0, 0.5, 0.75 or 1 times the prior twenty-session average true range. Enter in that direction at 15:31 and exit at 15:55 Eastern. Charge two basis points round trip.

## Comparison

Compare buying only after positive moves with trading both directions. Split 2008–2014 from 2015–2024 and keep the same clocks across equity, Treasury and gold funds.

## Recorded result

Earlier long-only results included 0.50 Sharpe for SPY at the half-range threshold. All 42 configurations lost in 2015–2024. A four-fund basket at the same threshold returned −0.49 long-only and −1.00 with both directions.

## Research value

2 + 3 + 2 + 1 — The earlier signal failed across assets and thresholds once a later period and short executable holding window were specified.

Reproducibility 1/2 — The upper endpoints of these reported development Sharpe ranges are all below zero. These five funds illustrate the broader comparison across eight instruments.

| Fund | Lowest Sharpe | Highest Sharpe |
| --- | --- | --- |
| SPY | −1.31 | −0.39 |
| QQQ | −0.97 | −0.23 |
| TLT | −1.70 | −0.12 |
| GLD | −2.56 | −0.83 |
| IWM | −2.01 | −0.73 |

## Related techniques

- [Separating signal sampling times from execution latency](../techniques/validation/decision-clock-shifts.md)

## Related leads

- [Midday signed trading volume as a predictor of the close](midday-signed-trading-volume-as-a-predictor-of-the-close.md)
- [Last-hour continuation after a large move](last-hour-continuation-after-a-large-move.md)

## Sources

- [Market intraday momentum](https://www.sciencedirect.com/science/article/pii/S0304405X18301351)
