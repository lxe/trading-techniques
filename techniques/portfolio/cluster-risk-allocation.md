# Applying a trend filter to hierarchical risk allocations

Allocate less to groups with high internal variance, then apply a trend filter to individual positions. Freeze the universe, lookback, clustering method and tie rule before comparing the resulting portfolio with a simpler weighting scheme.

1. Estimate a covariance matrix from a common window of synchronized daily returns available at the rebalance. Exclude series without a full window or with zero variance. Defer if no valid series remains.
2. Convert each correlation to distance `sqrt((1 − correlation) / 2)`. One reproducible choice is single linkage. Merge the closest clusters, using the smallest distance between their members. Resolve equal distances by sorted symbol IDs and place the cluster with the first ID on the left.
3. Read the leaves left to right. Recursively divide that ordering at its midpoint, with the smaller half on the left for odd lengths. For each half, normalize reciprocal diagonal variances to weights u, then compute group variance `V = uᵀΣu` using that half’s covariance matrix.
4. Give the left half the fraction `V_right / (V_left + V_right)` of the parent budget and the right half the remainder. Split evenly if both variances are zero. A single asset receives its parent’s entire allocation.

Suppose one group has estimated variance 0.04 and the other 0.01. The first receives 20% and the second 80%. If a bond fund assigned half of the second group falls below its two-hundred-session average, the portfolio moves its 40% to reserves. Rebuilding the tree after removing that bond fund would change the risk distribution of all remaining assets and answer a different question.

Cross a simple inverse-volatility baseline and the clustering method with the same trend filter enabled and disabled. Compare covariance windows, group assignments, realized risk contributions and turnover. Hold cash yield constant. Track improvements in periods where stocks and bonds lose together as well as periods when their returns offset.

## Research value

1 + 1 + 1 + 1 — Clustering changes the risk budget, but only for strategies that use a dependency tree.

## Project evidence

- [Applying a trend filter to hierarchical risk allocations](../../cases/study-cluster-risk-allocation.md)

## Related techniques

- [Preserving unused allocation when a signal turns off](../portfolio/inactive-budget.md)
- [Inverse volatility weights with a position ceiling](../portfolio/capped-weights.md)
