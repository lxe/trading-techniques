# Annual-high filters on an existing long-only momentum basket

**Lead W099C**

A stock rising rapidly from a deep decline can rank alongside a less damaged trend leader. The fraction of the prior annual high recovered could distinguish those cases.

## Proposed rule

At the monthly ranking, divide the latest closing price by the highest daily high over the last 252 sessions, using consistent split adjustments. Compare minimum ratios of 0.80 and 0.85 against no additional condition. Also multiply the existing trend score by the ratio so stocks can remain eligible.

## Comparison

Keep the original number of positions and retention threshold unchanged. Count remaining candidates after the new exclusion. Check whether the softer score modification performs differently in the earlier stress period and in development excluding 2020.

## Recorded result

The two thresholds cost 0.027 to 0.056 development Sharpe at double costs and reduced annual growth by 0.32 to 1.05 percentage points. Multiplication helped the earlier stress period by 0.015 to 0.022 Sharpe but lost 0.008 to 0.009 in development across the two configurations.

## Research value

1 + 2 + 1 + 1 — The smoother alternative removed the hard exclusion but still failed to improve the development results.

## Related techniques

- [Removing assets and shifting rebalance days](../techniques/validation/universe-ablations.md)

## Related leads

- [Ranking smooth trends near the annual high](ranking-smooth-trends-near-the-annual-high.md)
- [Annual highs and profitability with historical stock membership](annual-highs-and-profitability-with-historical-stock-membership.md)
- [Combining quiet trading volume with medium-term stock momentum](combining-quiet-trading-volume-with-medium-term-stock-momentum.md)

## Sources

- The 52-week high and momentum in the George and Hwang study (2004) · `src-c35bd1cafdfa`
