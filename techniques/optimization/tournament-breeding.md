# Reconstructing a genetic search from its parents

Sort eligible genetic proposals by decreasing score and keep the best 64 distinct paths. For each parent draw three pool indices with replacement and take the lowest index. Repeat independently for the other parent. For each coordinate toss a fair coin to choose the donor, then decide whether to mutate that coordinate.

A tournament drawing ranks 28, 3 and 19 selects rank 3. If two parents agree on a lunch exclusion, no amount of crossover changes that flag. A mutation or a fresh uniform proposal can restore the lost state. In one saved generation the winning child inherited from rows 1216 and 878 and marked only coordinate three for mutation, using zero-based indexing.

## Mutation and replay

A discrete mutation can redraw uniformly from the coordinate’s legal values or move one index in either direction. One implementation chose a fresh draw 45% of the time and a wrapped step otherwise. On an ordered axis the wrap connects the smallest value directly to the largest. Use reflecting boundaries if the intended change must stay local.

A mutation can redraw the original value. Counting mutation flags as parameter changes overstates movement. A uniform restart has no parents and should remain distinguishable from an offspring with no mutations.

Store parent row IDs, mutated indices and the decoded settings. For each ordinary child assert that both parents precede its generation, came from the adaptive arm and could supply every unmutated coordinate. Reconstruct the eligible pool before evaluating a new generation.

## Research value

0 + 1 + 0 + 0 — Selecting the best of three random draws is a standard way to choose a parent.

## Project evidence

- [Parent selection and exploration controls](../../cases/optimizer-breed.md)

## Related techniques

- [Encoding a search grid without replacement](../optimization/grid-encoding.md)
- [Measuring optimizer performance against random search](../optimization/equal-budget-search.md)
- [Increasing mutation after a stagnant search block](../optimization/adaptive-exploration.md)
- [Genetic search, uniform sampling and the cost of screening out candidates](../../guides/optimizer.md)
