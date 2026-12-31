# Shorting index additions after an unusually strong run-up

**Lead L235**

When a stock rallies before entering an index, the demand created by the change may subside after inclusion. A hedge can remove broad market exposure while leaving the risk of a further stock-specific rally.

## Proposed rule

For S&P 500 additions require a 20-session excess gain of at least 5%. Short 3% of portfolio value at 09:31 Eastern on the session after inclusion, limit total shorts to 15% and hold for 30 sessions. Hedge with SPY using the prior 126 sessions to estimate beta.

## Comparison

Freeze the entry clock, threshold and holding period. Compare with the reversed trade, then check the reserved years before considering other indices.

A separate extension would short December Nasdaq-100 additions and May or November MSCI USA additions at the next open when the prior twenty-session excess return is nonnegative. Keep the SPY hedge and thirty-session holding period. Russell additions were also suggested without a detailed schedule. Results for the 5% S&P 500 rule do not settle the question for these other indices.

## Recorded result

The stock shorts improved development Sharpe at all three cost levels under both exposure settings. In 2025–2026 every comparison reversed. At standard exposure and double costs the twelve-year maximum drawdown deepened from 5.47% to 7.02%. The strategy was rejected.

## Research value

3 + 3 + 2 + 1 — A diversified hedge and positive results across costs failed to protect the strategy from a reversal in the direction of individual stock moves.

Reproducibility 1/2 — The table pairs changes in portfolio Sharpe at the same exposure and cost assumptions. The underlying trade paths are unavailable.

| Exposure and sample | Base cost | Double cost | Triple cost |
| --- | --- | --- | --- |
| 1.0× development | +0.053 | +0.058 | +0.050 |
| 1.0× reserved | −0.161 | −0.137 | −0.133 |
| 1.4× development | +0.046 | +0.050 | +0.053 |
| 1.4× reserved | −0.083 | −0.073 | −0.064 |

## Related techniques

- [Freezing a hypothesis before validation](../techniques/design/frozen-tests.md)

## Related leads

- [Long-horizon rebounds after discretionary index deletions](long-horizon-rebounds-after-discretionary-index-deletions.md)
- [June small-cap index reconstitution](june-small-cap-index-reconstitution.md)

## Sources

- [Historical S&P 500 and Nasdaq-100 membership reconstruction scripts](https://github.com/thuningxu/sp500nq100)
- The Disappearing Index Effect · `src-0eb40559f9c3`
