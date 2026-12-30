# Accelerating block resampling with session multiplicities

When a bootstrap statistic depends only on sums, compress each sample into one integer per date. This avoids copying the same returns for every sampled block and every candidate.

## Circular block counts

For a calendar of T sessions and a block length B no longer than T, allocate T+B+1 zeros. Draw starts uniformly from 0 through T−1. For each start s and remaining sample length n, take m = min(B, n). Increment the array at s and decrement it at s+m. Reduce n by m and continue until n reaches zero. Use repeated-index accumulation for batched updates, such as `numpy.add.at`.

Prefix-sum the differences. Add the B overflow counts starting at T to the first B entries. Keep just the first T counts as a column. Multiplying a candidates-by-dates matrix by dates-by-replicates counts gives each resampled sum. Divide by T for means.

For five days and blocks of length three, start the first at index four and the second at index one. The first visits 4, 0, 1. Truncate the second to 1, 2. The count vector is [1, 2, 1, 0, 1]. Its dot product with the five daily returns equals the explicitly gathered sum.

## When the order matters

A count vector discards order. Drawdown, liquidation and other state-dependent statistics cannot be computed from it. Writing jumps with ordinary indexed assignment can also lose repeated indices.

Compare explicit circular draws with matrix multiplication for small cases, including coincident starts and a short final block. Require every column to sum to the exact sample length. Batch rows to bound memory while preserving a shared maximum across batches.

## Research value

3 + 3 + 2 + 1 — Folding the overflow of a circular block back onto the first sessions turns thousands of resampled means into one matrix product. Drawdown still needs the ordered paths.

## Project evidence

- [Selection adjustment within the first population](../../cases/optimizer-audit.md)

## Related techniques

- [Testing a selected result against the best chance improvement](../optimization/selection-maxima.md)
- [Paired block intervals for incremental performance](../validation/paired-bootstrap.md)
- [Genetic search, uniform sampling and the cost of screening out candidates](../../guides/optimizer.md)
