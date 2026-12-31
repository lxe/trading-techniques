# Short-dated volatility and participation filters

**Lead L003**

A quiet options market or thin participation may make an intraday breakout easier to reverse.

## Proposed rule

Skip or halve entries if yesterday’s VIX is below 16 and VIX1D/VIX falls below 0.75, 0.80 or 0.85. Use VIX9D before May 13, 2022. Separately require completed half-hour volume of 0.90, 1.00 or 1.15 times the same slot’s 14-day median.

## Comparison

Keep exits active. Compare filters separately across 2020–23 and 2024–26 at 0.5–2 bp.

## Recorded result

The one-day volatility ratio failed the screen. The relative-volume filter at 1.00–1.15 cut trade counts by 20–30% and raised local Sharpe from 1.19 to 1.27–1.29 at two basis points. Only the volume filter advanced for further testing.

## Research value

2 + 2 + 1 + 1 — Comparing entry gates separately isolated the relative-volume benefit and the 20–30% reduction in trades.

## Project evidence

- [Measuring breakout participation against the same clock interval](../cases/study-clock-relative-volume.md)
- [Short-horizon volatility and volume filters](../cases/horizon-gate.md)

## Related techniques

- [Measuring breakout participation against the same clock interval](../techniques/signals/clock-relative-volume.md)
- [Testing a one-day volatility filter before a breakout](../techniques/signals/short-volatility-horizon.md)

## Related leads

- [Options-market conditions for intraday participation](options-market-conditions-for-intraday-participation.md)
- [Index option gamma and intraday breakout profitability](index-option-gamma-and-intraday-breakout-profitability.md)

## Sources

- [The Market for 0DTE: The Role of Liquidity Providers in Volatility Attenuation](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4881008)
- [0DTEs: Trading, Gamma Risk and Volatility Propagation](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4692190)
