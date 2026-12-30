# Volatility curve inversion as an additional warning

**Lead S5072**

Near-term volatility rising relative to three-month volatility may signal pressure before price trends reverse.

## Proposed rule

Reduce exposure over VIX/VIX3M intervals of 0.90–1.05, 0.95–1.10 or 1.00–1.15. Compare five-day smoothing and acceleration in the three-month index.

## Comparison

Hold the sector correlation control fixed. Reject the added signal if all variants lower net performance without reducing drawdown.

## Recorded result

The seven volatility-curve variants reduced portfolio Sharpe by 0.0033–0.0262 and annualized growth by 7–37 basis points. None improved the existing sector stress adjustment.

## Research value

1 + 1 + 1 + 1 — Seven inversion and smoothing variants lose to the existing sector stress rule.

## Related leads

- [Reducing equity when the volatility curve inverts](reducing-equity-when-the-volatility-curve-inverts.md)
- [Portfolio-wide volatility inversion and safe havens](portfolio-wide-volatility-inversion-and-safe-havens.md)

## Sources

- [Cboe Volatility Index history (VIX, API download)](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv)
- [Cboe three-month volatility index history (VIX3M, API download)](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX3M_History.csv)
