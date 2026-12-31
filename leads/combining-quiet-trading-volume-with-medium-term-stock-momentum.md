# Combining quiet trading volume with medium-term stock momentum

**Lead W030A**

Winners whose trading activity has slowed may draw less speculative demand than equally strong stocks with a surge in volume.

## Proposed rule

At month-end rank stocks by twelve-month price momentum excluding the latest month. Rank them again by the negative logarithm of average daily volume over 21 sessions divided by its 252-session average. Average the two percentile ranks equally. In a separate arm, rank the close relative to the highest high of the past 252 sessions.

## Comparison

Compare momentum alone, the volume ratio alone, the combined score and proximity to the annual high. The recorded spread comparison used 75 stocks per side, a market hedge and next-open execution. A later comparison changed the funding model and the hedge.

## Recorded result

At double costs the initial comparison across the four ranking approaches produced standalone development Sharpe ratios of −0.48 to 0.16. Portfolio Sharpe declined by 0.180–0.317. A separate historical-constituent test reported Sharpe of −0.19 and −0.28 for low-volume momentum, against 0.00 and 0.09 for proximity to the annual high.

## Research value

1 + 2 + 1 + 1 — The separate component rankings distinguish a negative volume blend from the much weaker result for a price-only ranking.

## Related techniques

- [Momentum measured over the older half of the year](../techniques/signals/intermediate-momentum-window.md)

## Related leads

- [Quiet-volume screen for new stock purchases](quiet-volume-screen-for-new-stock-purchases.md)
- [Ranking smooth trends near the annual high](ranking-smooth-trends-near-the-annual-high.md)
- [Unusual volume in stock selection](unusual-volume-in-stock-selection.md)
- [Annual-high filters on an existing long-only momentum basket](annual-high-filters-on-an-existing-long-only-momentum-basket.md)

## Sources

- [Price Momentum and Trading Volume](https://doi.org/10.1111/0022-1082.00280)
- The 52-week high and momentum in the George and Hwang study (2004) · `src-c35bd1cafdfa`
