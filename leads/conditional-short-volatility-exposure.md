# Conditional short-volatility exposure

**Lead S5133**

A rising volatility futures curve and low cross-sector stress may identify periods with less risk of abrupt volatility spikes.

## Proposed rule

Allocate up to 5% to SVXY when VIX/VIX3M is below a threshold between 0.88 and 0.92 and the sector correlation stress measure permits exposure.

## Comparison

Check both the 2018 volatility shock and full-portfolio performance. Avoiding one exceptional loss did not compensate for overlap with existing exposures.

## Recorded result

The stress filter avoided the 2018 volatility shock. Standalone Sharpe reached 0.52–0.58, but adding the 5% position lowered combined Sharpe by 0.012–0.036 across cost levels.

## Research value

2 + 2 + 1 + 1 — Avoiding the volatility shock still leaves a profitable standalone trade harmful at a modest portfolio weight.

## Related techniques

- [Scaling exposure as sector correlations rise](../techniques/signals/correlation-brake.md)

## Related leads

- [Short volatility behind three simultaneous safety filters](short-volatility-behind-three-simultaneous-safety-filters.md)
- [Selling volatility in an upward-sloping futures curve](selling-volatility-in-an-upward-sloping-futures-curve.md)

## Sources

- [Cboe Volatility Index history (VIX, API download)](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv)
- [Cboe three-month volatility index history (VIX3M, API download)](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX3M_History.csv)
