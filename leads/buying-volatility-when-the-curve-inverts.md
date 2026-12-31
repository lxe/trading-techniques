# Buying volatility when the curve inverts

**Lead L175C**

A sudden increase in near-term option prices may warn of an equity decline.

## Proposed rule

Hold the mid-term volatility fund VIXM when VIX divided by three-month VIX exceeds one. Use the last published values before the trade.

## Comparison

Repeat with 2020 removed and attribute the hedge profit by month.

## Recorded result

The ten-year screen improved Sharpe by 0.037–0.091 and reduced drawdown from 7.94% to 6.23%. More than 95% of gains came from March 2020. The improvement failed the concentration test.

A later comparison capped defensive exposure at 15% and tested both the ratio crossing one and a gradual increase between 0.95 and 1.10. At double costs the two VIXM variants added 0.014 and 0.046 development Sharpe. Excluding 2020 turned these into losses of 0.090 and 0.093. Both also reduced Sharpe in 2008–2014 and 2022–2024.

## Research value

1 + 3 + 1 + 1 — One month generated over 95% of the volatility hedge gains and overturned a decade-wide result.

## Related techniques

- [Measuring dependence on a single crisis](../techniques/validation/event-concentration.md)

## Related leads

- [Volatility-of-volatility and curve stress](volatility-of-volatility-and-curve-stress.md)
- [Long volatility during synchronized market stress](long-volatility-during-synchronized-market-stress.md)

## Sources

- [Cboe Volatility Index history (VIX, API download)](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv)
- [Cboe three-month volatility index history (VIX3M, API download)](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX3M_History.csv)
