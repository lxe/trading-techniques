# Scaling crypto exposure continuously with trend strength

**Lead S6135**

Gradually reducing positions as trend strength weakens could limit losses during sustained declines in bitcoin and ether.

## Proposed rule

Divide the trend measure by trailing volatility in matching units. Map stronger positive scores to larger fractions of the existing allocation and cap exposure at the original maximum. Compare conventional volatility and downside-only volatility. Specify the score-to-weight curve before testing.

## Comparison

Hold the signal horizon and funding rules fixed. Compare growth over the full development sample with drawdown in 2022, when the proposed change should help most.

## Recorded result

The continuous variants reduced 2022 drawdown by 17 to 85 basis points. Across four configurations, development Sharpe fell by 0.008 to 0.049 and annual growth fell by 0.67 to 1.63 percentage points. The recorded comparison does not specify the full sizing curve.

## Research value

1 + 2 + 1 + 1 — The drawdown improvement was local to the motivating episode, while the full-period growth cost was substantial.

## Related techniques

- [Sizing trends when fast and slow returns disagree](../techniques/signals/fast-slow-states.md)

## Related leads

- [Volatility targeting with ranges and overnight gaps](volatility-targeting-with-ranges-and-overnight-gaps.md)
- [Tapering extreme crypto trends](tapering-extreme-crypto-trends.md)
- [Downside-only crypto volatility sizing](downside-only-crypto-volatility-sizing.md)

## Sources

- [The Science and Practice of Trend-Following Systems](https://arxiv.org/abs/2607.19497)
