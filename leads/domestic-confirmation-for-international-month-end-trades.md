# Domestic confirmation for international month-end trades

**Lead W104B**

A long-term trend filter may remove falling international funds just when a month-end rebalance expects a rebound. A simultaneous domestic rebalance signal is a separate way to require confirmation.

## Proposed rule

For each proposed purchase of EFA or EEM near month-end, require the fund above its own 100- or 200-session average. Compare with SPY above its 200-session average. In a separate variant require a positive SPY target from the same month-end rule on that decision date.

## Comparison

Compare each gate with unchanged trades and its opposite. Remove 2020 and examine the 2008–2014 stress period separately. Keep the domestic trading rule fixed so its own gains cannot be mistaken for the contribution of the filter. The network studies motivate checking information from another market. The specific price thresholds here are local proposals.

## Recorded result

Own-trend screens cut development Sharpe by 0.006 to 0.033 at double costs and lost to the inverted condition in all four models. The SPY trend test changed Sharpe by −0.005 to +0.003. The SPY target sign initially added 0.006 to 0.013, but removing 2020 left at most 0.007 and earlier stress results crossed zero.

## Research value

2 + 2 + 2 + 1 — Using the actual domestic signal looked more promising than using market direction alone. The improvement remained provisional after the crisis exclusion.

## Related techniques

- [Attributing returns to the preceding session’s market state](../techniques/validation/lagged-regime-attribution.md)

## Related leads

- [International equity momentum with a dollar filter](international-equity-momentum-with-a-dollar-filter.md)
- [Blending monthly and quarterly pension rebalancing signals](blending-monthly-and-quarterly-pension-rebalancing-signals.md)

## Sources

- [Markovian Shock-Source Tracing and Multidimensional Asset Roles in Exchange Rates, Gold Futures, and Bitcoin](https://arxiv.org/abs/2609.03437)
- [Follow the Leader: Enhancing Systematic Trend-Following Using Network Momentum](https://arxiv.org/abs/2501.07135)
