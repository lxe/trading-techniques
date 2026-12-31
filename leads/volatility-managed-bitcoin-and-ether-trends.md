# Volatility-managed bitcoin and ether trends

**Lead L071**

A multi-horizon trend vote may reduce dependence on one crypto breakout horizon.

## Proposed rule

At the prior daily close average the three signs of price minus its 20-, 50- and 100-day moving averages for each asset. Multiply each vote by the smaller of one and 12% divided by 30-day volatility. Divide by the asset count and rebalance only when weight differs by more than three percentage points.

## Comparison

Check actual futures listing dates, contract granularity, turnover and gaps between spot signals and futures execution.

## Recorded result

The 2018–2026 business-day replay reported a Sharpe ratio of 1.113 at ten basis points, 1.041 at twenty and 0.933 after an extra day of delay. In the shorter June 2021–November 2026 perpetual futures sample, actual funding reduced Sharpe from 0.713 to 0.647.

## Research value

1 + 2 + 2 + 1 — The perpetual contract replay measured funding drag separately from the longer history’s delay and fee tests.

## Sources

- [Risks and Returns of Cryptocurrency](https://www.nber.org/papers/w24877)

## Related leads

- [Capping the ether trend signal with Bitcoin’s trend](capping-the-ether-trend-signal-with-bitcoins-trend.md)
