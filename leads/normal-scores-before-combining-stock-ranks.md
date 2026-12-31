# Normal scores before combining stock ranks

**Lead W109**

A percentile rank gives each step the same weight. Converting each input to a normal score stretches the extremes, so one very high signal can outweigh several mediocre ones when the scores are averaged.

## Proposed rule

Within each date and factor assign ranks from 1 through N, with the strongest value last. Convert rank r by applying the inverse standard normal distribution function to (r − 0.5) divided by N. Average the resulting scores across capital return, short volume on rising days, filing speed and days to cover. Keep the signal directions and missing-data rules unchanged.

## Comparison

Compare ordinary percentile averages, clipped normal scores, an equal blend of the two and standardized raw signals. Separately replace the exclusion of the highest fifth of extreme stock gains with a continuous penalty on the normal score of those gains. A monotone transform of one rank alone should preserve its ordering. The cited prediction study transforms the quantity a model is trained to predict. Here the transformation applies to the inputs of a ranking, so the study provides motivation only.

## Recorded result

All five alternative composite scores lost to the percentile average in the later development window, despite some earlier gains. The separate smooth penalty comparison tested weights 0, 0.15, 0.25, 0.35 and 0.50. It lost 0.006 to 0.035 portfolio Sharpe at double costs and added 71 to 321 orders across the tested variants.

## Research value

2 + 3 + 2 + 1 — A transform that cannot change a single ranking changed a multi-input selection materially. The comparison also separates stronger tail influence from the effect of removing a hard exclusion.

Reproducibility 1/2 — Reported standalone Sharpe from mid-2018 through 2024. Each alternative can be compared with the same uniform-rank control. Individual daily ranks are unavailable.

| Composite | Sharpe |
| --- | --- |
| Uniform percentiles | 0.974 |
| Normal scores | 0.611 |
| Clipped at 2.5 | 0.589 |
| Clipped at 2 | 0.597 |
| Equal blend | 0.753 |
| Standardized signals | 0.464 |

## Related techniques

- [Cross-validating the rank of a selected strategy](../techniques/validation/selection-ranks.md)

## Related leads

- [Combining stock ranks before or after selection](combining-stock-ranks-before-or-after-selection.md)
- [Excluding stocks with the largest residual daily gains](excluding-stocks-with-the-largest-residual-daily-gains.md)

## Sources

- [Getting the Target Right in Return Prediction](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6615698)
- [Quantpedia 2026 quantitative research reading list](https://quantpedia.com/top-ten-blog-posts-on-quantpedia-in-2026/)
