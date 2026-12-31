# Broad-market confirmation for technology pullbacks

**Lead W104A**

A technology selloff might be safer to buy when the whole market is falling. The first check is whether an extra market condition would have stopped any trades.

## Proposed rule

Take the existing XLK entries that close below their lower trading band and in the bottom 15% of their daily range. For each, measure SPY’s fraction of its own high–low range above the low. Compare requiring SPY below 35% or 50% of that range with requiring a negative daily SPY return.

## Comparison

Use completed bars from the same session. Count disallowed entries under each rule and inspect the cases that differ from the original list. Separately evaluate a stricter condition that requires an active SPY trade, since a price decline and a filled position are different events. The network studies motivate checking information from another market. The specific price thresholds here are local proposals.

## Recorded result

All three price-based confirmations were already satisfied on the eligible technology entries in development. Their reported effect was zero. Requiring an active SPY trade lowered development Sharpe by 0.001 to 0.003 at double costs and earlier stress Sharpe by 0.006.

## Research value

2 + 2 + 2 + 1 — A plausible second signal had no independent decisions in this sample. Only a condition tied to the actual broad-market position changed behavior.

## Related techniques

- [Counting decisions a rule actually changes](../techniques/design/intervention-counts.md)

## Related leads

- [Buying low closes inside long-term uptrends](buying-low-closes-inside-long-term-uptrends.md)
- [Separating inactive trading limits from signal simplification](separating-inactive-trading-limits-from-signal-simplification.md)

## Sources

- [Markovian Shock-Source Tracing and Multidimensional Asset Roles in Exchange Rates, Gold Futures, and Bitcoin](https://arxiv.org/abs/2609.03437)
- [Follow the Leader: Enhancing Systematic Trend-Following Using Network Momentum](https://arxiv.org/abs/2501.07135)
