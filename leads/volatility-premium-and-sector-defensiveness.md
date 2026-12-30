# Volatility premium and sector defensiveness

**Lead S1393**

The spread between implied and recent realized volatility may forecast rotation into defensive sectors.

## Proposed rule

Subtract 20-session realized volatility from VIX in common annualized volatility units. Use the resulting spread to time consumer staples, utilities and health care relative to discretionary stocks, financials and industrials.

## Comparison

Compare against a static sector spread and inspect each period separately. Verify that both inputs are volatility levels rather than squared variances.

## Recorded result

The defensive versus cyclical spread scored 0.144 Sharpe in 2006–2026. The result turned negative in 2017–2019 (−0.51) and 2024–2026 (−0.22).

## Research value

1 + 1 + 0 + 1 — The sector spread reverses in two periods, a familiar stability test for a volatility premium signal.

## Related leads

- [Variance premium rotation between stocks and bonds](variance-premium-rotation-between-stocks-and-bonds.md)

## Sources

- [Cboe Volatility Index history (VIX, API download)](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv)
