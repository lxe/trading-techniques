# Weekly liquidity provision under elevated volatility

**Lead S1337**

Short-term reversal may become stronger during high-volatility periods when intermediaries reduce risk.

## Proposed rule

Evaluate a weekly reversal strategy across ten sectors, large US stocks and four currency markets. Compare unconditional signals with gates based on prior available VIX, including above 22 for stocks and above 25 for sectors.

## Comparison

Report active weeks and results across volatility bands. Check whether higher average payoffs compensate for sparse trades and trading costs.

## Recorded result

For large US stocks the unconditional reversal score was −0.02 Sharpe versus 0.421 with VIX above 22. Results were flat or negative during low-volatility 2015–2019, and the stronger recent high-volatility periods did not carry the full sample.

## Research value

1 + 2 + 1 + 1 — Comparing gated and unconditional reversal separates a high-volatility benefit from years of inactivity.

## Related techniques

- [Scaling within-industry reversal trades by market stress](../techniques/signals/industry-liquidity-reversal.md)

## Related leads

- [Stress-conditioned peer reversal](stress-conditioned-peer-reversal.md)

## Sources

- [Cboe Volatility Index history (VIX, API download)](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv)
