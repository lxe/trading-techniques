# Using option prices to scale macro exposure

**Lead S4784**

A forward volatility estimate might reduce macro equity risk earlier than a realized estimate.

## Proposed rule

Compare 20-day realized volatility with VIX, nine-day implied volatility and the larger of realized volatility and VIX, expressed in matching annualized units. Keep the same equity and defensive allocation signals.

## Comparison

Use the smaller of realized and implied volatility as an opposite control. The proposed alternatives trailed that control and the original allocation.

## Recorded result

The larger-of-realized-and-implied volatility rule produced macro Sharpe of 1.291 against 1.339 unchanged. Its opposite control reached 1.354.

## Research value

2 + 2 + 1 + 1 — The smaller volatility estimate beats the supposedly safer maximum in an explicit opposite control.

## Related leads

- [Forecast volatility for intraday sizing](forecast-volatility-for-intraday-sizing.md)
- [Implied-volatility inputs for defensive allocation](implied-volatility-inputs-for-defensive-allocation.md)

## Sources

- [Cboe Volatility Index history (VIX, API download)](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv)
- [Cboe nine-day volatility index history (VIX9D, API download)](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX9D_History.csv)
