# The declining spread between put writing and covered calls

**Lead R922**

A historical gap between two option-writing benchmarks might have disappeared before an investor could cover the cost of rolling positions.

## Proposed rule

Compare the annualized return spread of the Cboe put-writing benchmark over its buy-write benchmark by era. Estimate the annual bid–ask allowance for twelve monthly index-option rolls in the intended implementation.

## Comparison

Compare the latest gross spread with both ends of the assumed annual cost range. Inspect collateral treatment and strike selection before interpreting any persistent difference as mispricing.

## Recorded result

In 2015–2024 the reported gross advantage of 66 basis points a year fell 114 to 174 basis points short of the assumed 180 to 240 basis point annual roll budget. The early period alone would have suggested ample room.

## Research value

2 + 2 + 2 + 1 — An era split reverses the implementation decision before optimizing any strikes.

Reproducibility 1/2 — The latest spread minus each annual cost estimate gives the two shortfalls. Benchmark series and executable quotes would be needed for independent replication.

| Calendar years | Gross spread in basis points per year |
| --- | --- |
| 1991–2007 | 754 |
| 2008–2014 | 174 |
| 2015–2024 | 66 |

## Related techniques

- [Separating spread, slippage and borrow](../techniques/execution/cost-ladder.md)

## Related leads

- [Volatility-premium filter for hedged index options](volatility-premium-filter-for-hedged-index-options.md)
- [Equity variance premium in futures and funds](equity-variance-premium-in-futures-and-funds.md)
