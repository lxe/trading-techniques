# Turning a strategy off when its own returns weaken

**Lead W074**

Recent losses may indicate that a trading rule is deteriorating. Turning it off also removes its opportunity to participate in a rebound, and stopping its measurement can make re-entry impossible.

## Proposed rule

Maintain a second, continuously updated return series for the original strategy after its own trading costs. At month-end compare a short moving average of that cumulative value with a longer one, or use the sign of its trailing return. Hold bills while the switch is off. Continue computing the original strategy’s hypothetical returns so it can trigger re-entry.

## Comparison

Compare the switch with continuous exposure and a constant-weight strategy with the same average capital deployed. Include the cost of leaving and re-entering. Check drawdown depth and duration as well as Sharpe, and keep adjacent moving-average lengths visible.

## Evidence limitation

The recorded review of outside studies described mostly weaker risk-adjusted performance across switching rules. No separate matched portfolio test was recorded here. An isolated six- versus twelve-month setting does not establish a stable advantage.

## Research value

1 + 2 + 1 + 0 — Tracking the unmodified strategy during inactive months defines a usable re-entry clock. The matched-exposure comparison separates timing skill from simply investing less.

## Related techniques

- [Separating a signal from passive exposure](../techniques/design/matched-controls.md)

## Related leads

- [Volatility control using feedback from managed returns](volatility-control-using-feedback-from-managed-returns.md)
- [Worst-period Sharpe and market drift during actual holding windows](worst-period-sharpe-and-market-drift-during-actual-holding-windows.md)

## Sources

- [Switching tactical allocation strategies with equity-curve trends](https://allocatesmartly.com/surfing-the-equity-curve-using-trend-following-to-switch-strategies-on-and-off/)
