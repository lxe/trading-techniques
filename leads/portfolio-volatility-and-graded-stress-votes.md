# Portfolio volatility and graded stress votes

**Lead L057**

Sizing a mixed equity book from one index and switching all exposure at once may exaggerate risk changes.

## Proposed rule

Use 20-day volatility of an equal SPY and QQQ portfolio or size each half by 12% divided by its own volatility, bounded at 35–85%. Map zero to three stress votes to 100%, 75%, 25% and 0% equity allocation.

## Comparison

Compare a continuous fraction equal to (0.85 minus mean stress percentile) divided by 0.30, clipped to zero through one. Vary the denominator independently.

## Recorded result

The continuous stress rule raised the 18-year Sharpe ratio from 1.198 to 1.222 and cut turnover by 22%. Over 2020–2026 the ratio moved from 1.215 to 1.245.

## Research value

2 + 2 + 1 + 1 — Replacing discrete stress votes with a continuous allocation reduced turnover by 22% and improved both sample scores.

## Related leads

- [Sizing two equity funds by their own volatility](sizing-two-equity-funds-by-their-own-volatility.md)
- [Stress ramp and trend direction sensitivity](stress-ramp-and-trend-direction-sensitivity.md)
- [Gradual exposure cuts as stress rises](gradual-exposure-cuts-as-stress-rises.md)
