# Capping individual equity dip positions

**Lead S4988**

High-volatility sessions may justify smaller mean-reversion positions, but they may also contain the strongest rebounds.

## Proposed rule

Scale SPY and XLK dip trades separately by the smaller of one and annual risk target divided by 20-day realized volatility. Test targets of 14%, 16%, 18% and 20%.

## Comparison

Invert the sizing rule at 16% and compare worst drawdown. The caps reduced performance even under higher execution costs.

## Recorded result

At doubled costs the individual dip caps reduced portfolio Sharpe by 0.0093–0.0151. Drawdown rose from 6.73% to 6.79–6.81%.

## Research value

1 + 1 + 1 + 1 — Individual dip caps slightly worsen both Sharpe and drawdown at doubled costs.

## Related leads

- [Volatility parity between dip trades](volatility-parity-between-dip-trades.md)
- [Volatility sizing for closing-range reversals](volatility-sizing-for-closing-range-reversals.md)
