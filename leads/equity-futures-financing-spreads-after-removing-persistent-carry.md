# Equity futures financing spreads after removing persistent carry

**Lead S6073**

An apparent contrarian financing signal can conceal permanent long equity exposure when the quoted futures spread includes expected distributions.

## Proposed rule

Annualize the quarterly deferred-to-front price ratio minus one by multiplying by four. Subtract the three-month rate expressed as a decimal. Compare the sign of the raw spread with its standardized deviation over 252 sessions.

## Comparison

Count long days and compare static equity exposure. Rebalance monthly instead of daily and repeat on earlier dates. Check the treatment of expected dividends.

## Recorded result

The raw spread had a median of −1.44%. Its contrarian rule scored 0.80 Sharpe but behaved like long SPY. Standardizing produced a momentum trade that weakened outside the development period.

## Research value

2 + 3 + 1 + 1 — Centering a dividend-sensitive financing proxy exposed a largely directional trade.

Reproducibility 1/2 — The figures concern the standardized momentum variant. They isolate sample and timing sensitivity without comparing the raw and centered signs as identical trades.

| Test | Sharpe |
| --- | --- |
| Development | 0.61 |
| 2011–2014 | −0.21 |
| Monthly rebalance | −0.03 |

## Related techniques

- [Separating a signal from passive exposure](../techniques/design/matched-controls.md)

## Related leads

- [Bitcoin cash and carry after charging both legs](bitcoin-cash-and-carry-after-charging-both-legs.md)
- [Replacing fund exposure with futures contracts](replacing-fund-exposure-with-futures-contracts.md)

## Sources

- [US Treasury yield curve methodology](https://home.treasury.gov/policy-issues/financing-the-government/interest-rate-statistics/treasury-yield-curve-methodology)
