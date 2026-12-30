# Sizing two equity funds by their own volatility

**Lead L178C**

A fixed split may give the technology fund disproportionate influence on the portfolio.

## Proposed rule

Split the available equity allocation between SPY and XLK in proportion to each fund’s inverse realized volatility, with both estimates measured before trading.

## Comparison

Hold the total equity budget fixed and compare across three cost levels.

## Recorded result

Development Sharpe increased by 0.005, 0.005 and 0.007.

## Research value

0 + 1 + 0 + 1 — The fixed risk budget allows a useful cost comparison, though the volatility window is missing.

Reproducibility 1/2 — The project’s 2015–2024 development runs report these portfolio Sharpe ratios at ordinary, double and triple trading costs. Compare each row with the control in the same column. The daily returns are unavailable.

| Variant | 1× | 2× | 3× |
|---|---:|---:|---:|
| Unchanged portfolio | 2.7215 | 2.5103 | 2.2924 |
| Inverse volatility | 2.7266 | 2.5154 | 2.2993 |

## Related leads

- [Portfolio volatility and graded stress votes](portfolio-volatility-and-graded-stress-votes.md)
- [Relative strength between technology and broad equities](relative-strength-between-technology-and-broad-equities.md)
- [Volatility parity between dip trades](volatility-parity-between-dip-trades.md)
