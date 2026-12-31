# Cross-asset futures carry with equal risk across three markets

**Lead W082A**

Carry inferred from adjacent contracts might complement directional trend. Equal risk per asset class limits the influence of having more commodity contracts than currencies or rates.

## Proposed rule

Use four interest-rate contracts, six currencies and sixteen commodities. Assign one third of the risk budget to each group. Form separate portfolios based on each market’s own price trend and on the annualized price difference between eligible nearby and deferred contracts. Freeze the delivery buffer, roll schedule and within-group weighting before comparing combinations.

## Comparison

Test each component alone, combinations, a version that changes lookbacks with equity volatility and a long-only restriction. Compare independent performance with adding exposure equal to half of portfolio value without reducing existing positions.

## Recorded result

Eleven specifications on 2010–2024 data failed the screen. Trend scored 0.04 Sharpe and carry −0.11. Combined versions ranged from −0.03 to +0.01, rising to +0.05 to +0.09 with adaptive lookbacks. The added exposure reduced portfolio Sharpe by 0.130 to 0.315. Exact contract calendars and within-group signals were unavailable.

## Research value

2 + 2 + 2 + 1 — The experiment separates weak carry from a failure of portfolio integration. Broadening the market list left both the component and the aggregate comparisons weak.

## Related techniques

- [Testing a futures curve signal through a proxy](../techniques/signals/curve-carry.md)

## Related leads

- [Non-equity futures trend diversification](non-equity-futures-trend-diversification.md)
- [Combining Treasury futures carry with bond trend signals](combining-treasury-futures-carry-with-bond-trend-signals.md)
- [Volatility-adaptive rotation funded by an independent allocation or idle cash](volatility-adaptive-rotation-funded-by-an-independent-allocation-or-idle-cash.md)
