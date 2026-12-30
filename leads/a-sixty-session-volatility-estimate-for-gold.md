# A sixty-session volatility estimate for gold

**Lead L179C**

A longer volatility window may smooth gold position changes.

## Proposed rule

Use 60 completed sessions of gold returns for realized volatility in the sizing calculation. Retain the original risk target and limits.

## Comparison

Compare peak loss and turnover as well as growth. Check for excess exposure when volatility rises quickly.

## Recorded result

Development Sharpe fell by 0.003 and drawdown reached 8.40%.

## Research value

0 + 1 + 0 + 1 — A longer gold window changes Sharpe little while peak loss reaches 8.40%.

Reproducibility 1/2 — The project’s 2015–2024 development runs report these portfolio Sharpe ratios at ordinary, double and triple trading costs. Compare each row with the control in the same column. The daily returns are unavailable.

| Variant | 1× | 2× | 3× |
|---|---:|---:|---:|
| Unchanged portfolio | 2.7215 | 2.5103 | 2.2924 |
| 60-session estimate | 2.7183 | 2.5091 | 2.2915 |

## Related leads

- [Capping defensive gold by realized volatility](capping-defensive-gold-by-realized-volatility.md)
- [Gold risk target within a crypto and gold allocation](gold-risk-target-within-a-crypto-and-gold-allocation.md)
