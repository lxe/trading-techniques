# Month-end reversal sizing and stock concentration

**Lead L162**

Month-end equity and bond rebalancing may justify more exposure without changing the stock selection rule.

## Proposed rule

Six sessions before month-end counting today, freeze the negative month-to-date returns of SPY, XLK, EFA and EEM relative to IEF, scaled to saturate at four percentage points. Volatility-adjust the weights, reverse them on the last session and vary the basket multiplier from 0.60 to 1.00.

## Comparison

Separately compare monthly portfolios of six to ten stocks and twelve stocks to isolate concentration effects.

## Recorded result

Raising the month-end reversal multiplier from 0.60 to 0.80 lifted 2015–2024 Sharpe by 0.021 at unchanged 7.94% drawdown. In 2025–2026 the gain narrowed to 0.004. Stock concentration was less stable, with eight names scoring 2.685 in development and seven scoring 2.641.

## Research value

0 + 1 + 1 + 1 — Testing adjacent holding counts distinguishes a fragile concentration result from steadier changes in reversal exposure.

Reproducibility 1/2 — The project’s 2015–2024 development runs report these portfolio Sharpe ratios at ordinary, double and triple trading costs. Compare each row with the control in the same column. The daily returns are unavailable.

| Variant | 1× | 2× | 3× |
|---|---:|---:|---:|
| Unchanged portfolio | 2.6810 | 2.4729 | 2.2605 |
| Multiplier 0.70 | 2.6926 | 2.4828 | 2.2663 |
| Multiplier 0.80 | 2.7019 | 2.4913 | 2.2758 |
| Multiplier 0.90 | 2.7089 | 2.4944 | 2.2768 |
| Multiplier 1.00 | 2.7124 | 2.4977 | 2.2798 |
| Eight stocks only | 2.6851 | 2.4803 | 2.2746 |

## Related techniques

- [Estimating rebalancing pressure from portfolio drift](../techniques/signals/allocation-drift.md)

## Related leads

- [Conditional stock and bond rebalancing flow](conditional-stock-and-bond-rebalancing-flow.md)
- [Adding calendar strategies without displacing the core](adding-calendar-strategies-without-displacing-the-core.md)
