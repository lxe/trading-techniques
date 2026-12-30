# Comparing index skew, credit and calendar spreads

**Lead L045**

Option skew, downside insurance and volatility term structure may offer different exposure to stress.

## Proposed rule

After monthly expiration require prior VIX/VIX3M below 0.98. Test a short 25-delta put with a long 25-delta call, a 30/10-delta put credit spread and an at-the-money 30/60-day calendar. Require implied volatility two points above 20-day realized volatility for the first two.

## Comparison

Cross bid and ask, check delta at 15:45 Eastern and compare exits including ±35% on the calendar.

## Recorded result

At actual bid and ask quotes over 2008–2025, risk reversals scored 0.22–0.25 Sharpe and put spreads 0.15–0.38. Calendar spreads scored −1.32 to −1.25.

## Research value

1 + 2 + 2 + 1 — Crossing actual quotes separated a deeply negative calendar trade from two modestly positive option structures.

## Related leads

- [Volatility-premium filter for hedged index options](volatility-premium-filter-for-hedged-index-options.md)

## Sources

- [Cboe DataShop interval quotes for listed options](https://datashop.cboe.com/option-quote-intervals)
- [Cboe Volatility Index history (VIX, API download)](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv)
- [Cboe three-month volatility index history (VIX3M, API download)](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX3M_History.csv)
