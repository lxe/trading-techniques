# One annual loss-harvesting pass on a long-short portfolio

**Lead W048**

Concentrating loss realization in one annual review may reduce interference with the main stock ranking.

## Proposed rule

Model a November 20 review for positions down at least 15%. Exclude securities held elsewhere in the portfolio and impose a replacement interval longer than 31 days as a simulation assumption. Count substitutions separately on long and short positions.

Two earlier proposals change which lots can trade. In the first, keep a long position with an unrealized gain above 5% and age of 300–365 days until day 366 if it still ranks in the top half. In the second, realize losses beyond 5% on positions younger than 365 days at quarterly rebalances or during a monthly review. Test replacement with the next eligible stock in the same sector. Treat all holding periods as experiment inputs.

## Comparison

Run the gain and loss rules separately against an unchanged ranking. Compare identical portfolio budgets before modeled taxes. Track drift and turnover alongside the separate modeled tax effect. Do not infer eligibility from the waiting interval.

## Recorded result

The figures below concern the November rule. They do not establish the value of waiting to sell winners or of using a 5% loss threshold. The ten-year funded portfolio made 23 long and 208 short substitutions. Both funding variants traded slightly lower pretax growth for shallower drawdown. The later overlay also trailed the original in 2025–2026.

## Research value

2 + 2 + 1 + 1 — Substitution counts exposed a strong concentration in the short book and a measurable pretax cost.

Reproducibility 1/2 — The reported annual growth rates concern 2015–2024 portfolio simulations before tax. Neither pair estimates the final after-tax advantage.

| Funding | Unchanged | Annual review |
| --- | --- | --- |
| 80% core and 20% stock strategy | 26.76% | 26.64% |
| Half-size overlay | 33.69% | 33.50% |

## Related techniques

- [Separating a signal from passive exposure](../techniques/design/matched-controls.md)

## Related leads

- [Choosing an index hedge over individual stock shorts](choosing-an-index-hedge-over-individual-stock-shorts.md)

## Sources

- Loss Harvesting or Gain Deferral? A Surprising Source of Tax Benefits of Tax-Aware Long-Short Strategies · `src-25a6d63d5591`
- [The Tax Benefits of Pre-Tax Alpha](https://www.aqr.com/Insights/Research/Working-Paper/The-Tax-Benefits-of-Pre-Tax-Alpha)
- [AQR on tax-aware long–short strategies versus direct indexing, part III](https://www.aqr.com/Insights/Research/Tax-Aware-Investing/Misconceptions-about-Tax-Aware-Long-Short-Misleading-Parallels-with-Direct-Indexing-Part-III)
- [AQR on tax-aware long–short strategies versus direct indexing, part II](https://www.aqr.com/Insights/Research/Tax-Aware-Investing/Misconceptions-about-Tax-Aware-Long-Short-Misleading-Parallels-with-Direct-Indexing-Part-II)
- [AQR on tax-aware long–short strategies versus direct indexing, part I](https://www.aqr.com/Insights/Research/Tax-Aware-Investing/Misconceptions-about-Tax-Aware-Long-Short-Misleading-Parallels-with-Direct-Indexing-Part-I)
- [AQR research collection on tax-aware investing](https://aqr.com/Insights/Research/Tax-Aware-Investing)
