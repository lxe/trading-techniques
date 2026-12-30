# Locking a structurally different finalist before validation

Lock a second adaptive finalist to find out whether a promising score depends on a narrow neighborhood. Select it entirely on the development sample.

Rank the adaptive and uniform arms separately with a stable proposal ID as tie-breaker. Keep both winners. Scan down the adaptive ranking until a proposal differs from its winner on at least three parameter axes and produces a different return path. If none qualifies, record the empty slot. Write the settings and data fingerprints before opening the evaluation period.

## Distance in a discrete grid

Count how many coordinates differ, regardless of their numeric distance. With a minimum of three, a change from the lowest to highest risk allocation alone still fails. In the first archived run the three choices were rows 1558, 4211 and 3935. Locking the third choice provides a test of another mechanism even if the leading family proves fragile.

Choosing the best later result among three locked candidates still uses that period for selection. A large coordinate distance can also come from inactive parameters.

Rebuild the frozen choices from sorted development rows, checking arm, minimum distance and distinct path. Compare the stored hashes before loading later results. Label any winner chosen after that point as exploratory and preserve negative-score choices as diagnostics.

## Research value

2 + 2 + 1 + 1 — A dissimilar alternative helps distinguish a winning neighborhood from a single fortunate path.

## Project evidence

- [Three development choices and the later diagnostic](../../cases/optimizer-lock.md)

## Related techniques

- [Freezing a hypothesis before validation](../design/frozen-tests.md)
- [Detecting distinct settings that produce the same return path](../optimization/path-deduplication.md)
- [Genetic search, uniform sampling and the cost of screening out candidates](../../guides/optimizer.md)
