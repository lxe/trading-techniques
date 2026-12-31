# Monetizing deep downside puts against an already defensive portfolio

**Lead W014**

An option hedge that protects a passive equity holding can cost more than it saves on a strategy already reducing exposure in declines.

## Proposed rule

Spend 0.5% to 3% of capital annually on deeply out-of-the-money SPY puts. Test strikes 25% below spot and standing exit orders at 15 to 50 times the premium. Use executable bid and ask observations for exits and purchases.

## Comparison

Compare the same hedge against passive SPY and a defensive portfolio. Remove 2020 and measure drawdown alongside annual premium spent.

## Recorded result

A 3% budget with a 50-fold sale trigger cut SPY drawdown from 51.9% to 43.7% in the earlier crisis. Against the defensive portfolio the hedge improved no more than one of nine non-2020 years. The leveraged version lost 0.035 to 0.293 Sharpe without 2020.

## Research value

2 + 3 + 2 + 1 — Changing the hedge target overturned the apparent value of a successful crisis payout.

## Related techniques

- [Testing a new strategy in a shared account](../techniques/portfolio/marginal-contribution.md)

## Related leads

- [Volatility-premium filter for hedged index options](volatility-premium-filter-for-hedged-index-options.md)
- [Long volatility during synchronized market stress](long-volatility-during-synchronized-market-stress.md)

## Sources

- [Cboe CLLZ zero-cost collar index history](https://cdn.cboe.com/api/global/us_indices/daily_prices/CLLZ_History.csv)
- [Cboe VXTH tail hedge index history](https://cdn.cboe.com/api/global/us_indices/daily_prices/VXTH_History.csv)
