# Intraday stock accumulation versus broad market effects

**Lead L136**

Daytime price strength could reveal accumulation obscured by overnight moves or rate sensitivity.

## Proposed rule

Skip the latest five sessions. Subtract 126-day market beta times the index’s open-to-close log return and rank 90-day cumulative residuals by fitted slope times fit quality. Test an equal blend with close-to-close scores and a separate two-factor regression including long Treasuries. Keep twelve stocks with retention through rank twenty-four.

## Comparison

Hold the monthly selection clock fixed against a single-factor close-to-close benchmark.

## Recorded result

Across 2015–2024 the alternative stock rankings scored 0.927 to 1.109 Sharpe, below 1.208 for the daily market-adjusted trend. Adding Treasury returns was the strongest alternative, but it also trailed at double costs.

## Research value

1 + 2 + 2 + 1 — Matched daily, intraday, overnight and two-factor rankings test where the information in the price path resides.

## Related leads

- [Stock ranking by intraday residual trends](stock-ranking-by-intraday-residual-trends.md)
- [Blending daily and intraday stock trend ranks](blending-daily-and-intraday-stock-trend-ranks.md)
- [Stock trends after removing equity and rate exposure](stock-trends-after-removing-equity-and-rate-exposure.md)

## Sources

- [Residual momentum](https://ideas.repec.org/a/eee/empfin/v18y2011i3p506-521.html)
- [A tug of war: Overnight versus intraday expected returns](https://ideas.repec.org/a/eee/jfinec/v134y2019i1p192-213.html)
