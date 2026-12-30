# Trend-filtered hierarchical risk allocation

**Lead L062**

Grouping correlated funds before weighting may reduce redundant exposures without forcing investment in falling assets.

## Proposed rule

At month-end cluster SPY, QQQ, TLT, IEF, GLD, XLP and XLU by correlation distance over 126 or 252 days. Recursively split risk by inverse cluster variance. Next session retain weights only above the 200-day average and move rejected weights to BIL.

## Comparison

Compare sample and shrinkage estimates, linkage choices and a 200-day cash-relative hurdle. Check turnover and the effect of a 20–30% allocation.

## Research value

1 + 1 + 1 + 0 — Combining a trend gate with clustered weights leaves the linkage and covariance comparisons unmeasured.

## Project evidence

- [Applying a trend filter to hierarchical risk allocations](../cases/study-cluster-risk-allocation.md)

## Related techniques

- [Applying a trend filter to hierarchical risk allocations](../techniques/portfolio/cluster-risk-allocation.md)

## Sources

- Building Diversified Portfolios that Outperform Out of Sample · `src-469a16cefe1a`
