# Forecast volatility for intraday sizing

**Lead S4775**

Implied volatility may anticipate changes in risk before trailing realized volatility catches up.

## Proposed rule

Replace the 14-day realized-volatility input for Nasdaq trades with prior-day VIX, nine-day implied volatility or the larger of realized volatility and VIX. Also test blends at 30%, 50% and 70%.

## Comparison

Keep entry decisions fixed and compare the seven years through 2024 under three cost levels. All alternatives weakened the result.

## Recorded result

From 2018 to 2024, implied-volatility sizing reduced intraday Sharpe from 2.138 to 2.097–2.131. At triple costs, the range was 1.367–1.391 against 1.397 unchanged.

## Research value

1 + 1 + 1 + 1 — Prior-day implied estimates trail realized sizing even under triple costs.

Reproducibility 1/2 — Compare the original Nasdaq rule with the range across the volatility variants in the 2018–2024 screen. Even the highest Sharpe in each column trails its control. The records do not identify a single best variant across costs.

| Intraday Sharpe | 1× costs | 2× costs | 3× costs |
|---|---|---|---|
| Unchanged | 2.138 | 1.770 | 1.397 |
| Implied volatility variants | 2.097–2.131 | 1.735–1.763 | 1.367–1.391 |

## Related leads

- [Using option prices to scale macro exposure](using-option-prices-to-scale-macro-exposure.md)

## Sources

- [Cboe Volatility Index history (VIX, API download)](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv)
- [Cboe nine-day volatility index history (VIX9D, API download)](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX9D_History.csv)
