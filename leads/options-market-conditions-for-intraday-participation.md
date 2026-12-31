# Options-market conditions for intraday participation

**Lead S4779**

Short-dated options and tail demand may distinguish strong breakouts from choppy conditions.

## Proposed rule

Require VIX9D/VIX of at least 0.85 or 0.90. Separately test volatility-of-volatility index VVIX above 80 or 85 and a SKEW ceiling of 145. Compare hard exclusions with 1.2 versus 0.8 sizing multipliers.

## Comparison

Check whether changes to entry size or frequency reduce drawdown as well as net trading costs.

## Recorded result

Requiring a nine-day to monthly volatility ratio of at least 0.85 or 0.90 yielded Sharpe of 1.955 and 1.853 against 2.138 unchanged. The SKEW ceiling increased drawdown to 4.21%.

## Research value

1 + 1 + 1 + 1 — Volatility-curve thresholds weaken entries and the skew ceiling increases drawdown.

Reproducibility 1/2 — The 2018–2024 screen reports intraday Sharpe at ordinary costs. Raising the volatility-ratio threshold from 0.85 to 0.90 cost another 0.102 Sharpe units.

| Condition | Sharpe |
|---|---|
| Unchanged | 2.138 |
| VIX9D / VIX ≥ 0.85 | 1.955 |
| VIX9D / VIX ≥ 0.90 | 1.853 |
| SKEW ≤ 145 | 1.878 |

## Related leads

- [Short-dated volatility and participation filters](short-dated-volatility-and-participation-filters.md)
- [Index option gamma and intraday breakout profitability](index-option-gamma-and-intraday-breakout-profitability.md)
- [Short-term volatility inversion and downside skew](short-term-volatility-inversion-and-downside-skew.md)
- [Option-surface filters for Nasdaq entries](option-surface-filters-for-nasdaq-entries.md)

## Sources

- [Cboe nine-day volatility index history (VIX9D, API download)](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX9D_History.csv)
- [Cboe Volatility Index history (VIX, API download)](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv)
- [Cboe volatility of VIX history (VVIX, API download)](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VVIX_History.csv)
- [Cboe SKEW Index daily history](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/SKEW_History.csv)
