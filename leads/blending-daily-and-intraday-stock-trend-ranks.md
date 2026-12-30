# Blending daily and intraday stock trend ranks

**Lead L136B**

Intraday returns might add information without discarding the overnight portion of a trend.

## Proposed rule

Skip five recent sessions at each monthly selection. For both close-to-close and open-to-close returns remove estimated market exposure, then fit 90-session trends to cumulative residuals. Standardize slope times fit quality across stocks and average the two scores equally. Select twelve, retaining incumbents through rank twenty-four.

## Comparison

Compare each component separately and shift scores by 252 sessions.

## Recorded result

The equal blend of daily and intraday rankings scored 0.999 Sharpe over 2015–2024. Increasing the daily share to 70% raised it to 1.087, still below 1.208 for the daily ranking alone.

## Research value

0 + 1 + 0 + 1 — Progressively reducing the intraday share quantifies the cost of diluting the existing ranking.

## Related leads

- [Intraday stock accumulation versus broad market effects](intraday-stock-accumulation-versus-broad-market-effects.md)
