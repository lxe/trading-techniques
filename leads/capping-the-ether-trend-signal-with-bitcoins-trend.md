# Capping the ether trend signal with Bitcoin’s trend

**Lead S6163**

Bitcoin (BTC) and ether (ETH) can give different trend signals. A cap lets the weaker Bitcoin signal restrict an ether purchase while leaving the Bitcoin position unchanged.

## Proposed rule

When the Bitcoin signal is available, replace the ether signal with the smaller of the two signals. Then apply the original 65% Bitcoin and 35% ether weights. For example, signals of 0.4 and 0.8 allocate 26% of the cryptocurrency budget to Bitcoin and 14% to ether. Without the cap, ether would receive 28%. An unavailable Bitcoin signal leaves the ether rule unchanged.

## Comparison

Compare independent signals, a rule that blocks ether only when Bitcoin has zero exposure, the reverse cap and a Bitcoin-only allocation. Separate the dates on which the cap binds from dates when both versions hold the same positions.

## Recorded result

At double costs the cap increased the development Sharpe ratio by 0.047–0.051 across four funding models. The initial 2025–2026 summary reported improvements in three models. A later audit of 498 trading days found two improvements and two small declines at ordinary costs. At double costs it found three improvements and one tie. The comparison below preserves the audit’s separate cost assumptions.

## Research value

2 + 2 + 1 + 1 — Applying the cap before the allocation weights preserves the intended split when the signals agree. Reversing the cap tests whether either asset could play the same role.

Reproducibility 1/2 — Each cell gives the change in portfolio Sharpe relative to using independent signals. Compare the signs across the two rightmost columns. The table reports the project’s estimates. Daily returns are unavailable.

| Funding model | Development, double costs | 2025–2026, ordinary costs | 2025–2026, double costs |
|---|---:|---:|---:|
| Cash | +0.050 | −0.006 | +0.015 |
| Limited margin | +0.051 | −0.001 | 0.000 |
| Unlevered margin | +0.048 | +0.011 | +0.012 |
| Margin at 1.4× exposure | +0.047 | +0.005 | +0.006 |

## Related techniques

- [Testing whether a second index confirms a breakout](../techniques/signals/peer-confirmation.md)
- [Separating replacement value from reducing incumbent exposure](../techniques/portfolio/scaled-incumbent.md)

## Related leads

- [Volatility-managed bitcoin and ether trends](volatility-managed-bitcoin-and-ether-trends.md)
- [Tilting Bitcoin exposure with the ether exchange ratio](tilting-bitcoin-exposure-with-the-ether-exchange-ratio.md)
