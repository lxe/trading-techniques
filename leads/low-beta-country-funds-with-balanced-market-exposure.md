# Low-beta country funds with balanced market exposure

**Lead W015A**

Lower-beta countries might outperform higher-beta countries after both groups carry similar market exposure.

## Proposed rule

Estimate each country fund’s beta against a common broad equity benchmark over 252 completed sessions. Each month buy the lowest-beta quartile and short the highest. Scale each side by the inverse of its estimated basket beta. Prespecify a floor for unstable estimates.

## Comparison

Compare ordinary regression and betas shrunk toward one. Run a long-only comparison against the opposite quartile and an equal-weight basket so leverage and borrow cannot explain the ranking result.

## Recorded result

Across ten country funds the spread returned −0.36 to −0.22 Sharpe in 2008–2014 and −0.49 to −0.40 in 2015–2024. The long-only comparison also favored the high-beta group. A nine-sector comparison gave negative results under both dollar and beta matching.

## Research value

1 + 2 + 1 + 1 — The unlevered ranking and the two-sided portfolio both undermine the low-beta selection premise.

Reproducibility 1/2 — The long-only Sharpe comparison isolates the ordering of the three reported alternatives without requiring a short position.

| Country selection | Sharpe |
| --- | --- |
| Low beta | 0.18 |
| Equal weight | 0.22 |
| High beta | 0.24 |

## Related techniques

- [Balancing market sensitivity across low- and high-beta stocks](../techniques/portfolio/sector-beta-spread.md)

## Related leads

- [Sector-relative low beta with explicit hedging](sector-relative-low-beta-with-explicit-hedging.md)
- [Inverse funds for international equity signals](inverse-funds-for-international-equity-signals.md)

## Sources

- [Betting against beta](https://ideas.repec.org/a/eee/jfinec/v111y2014i1p1-25.html)
