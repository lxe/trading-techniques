# Pausing paired trades after spread instability

**Lead L041**

A normally reverting relationship can break following a sudden rise in residual variance.

## Proposed rule

Across eight ETF pairs, estimate a daily 60-day log-price hedge ratio, standardized spread and autoregressive coefficient. Fade two-standard-deviation deviations next session only below 0.94 persistence and when accumulated squared standardized errors less 1.5, floored at zero, stay below 8 or 12.

## Comparison

Exit within 0.25 standard deviations, above the cumulative threshold or at 0.97 persistence. Include trading and borrow costs.

## Recorded result

The change detector scored −0.584 to −0.165 Sharpe over 2008–2026 after costs and borrow. Plain pairs scored 0.125–0.247 but lost money in both 2020–2023 and 2025–2026.

## Research value

2 + 2 + 1 + 1 — The change detector turned an already fragile pairs result negative, giving a reason to test instability filters against plain spreads.

## Project evidence

- [Pausing pairs trades after a change in spread behavior](../cases/study-spread-change-detection.md)

## Related techniques

- [Pausing pairs trades after a change in spread behavior](../techniques/signals/spread-change-detection.md)

## Sources

- [Pairs Trading: A Change Point Perspective](https://arxiv.org/abs/2612.35567)
