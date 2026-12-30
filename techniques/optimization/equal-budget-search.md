# Measuring optimizer performance against random search

Measure how quickly a search finds high-scoring settings by giving a uniform sampler the same budget of distinct accepted proposals. Keep its draws out of the adaptive parent pool. Use identical market inputs, fitness function and feasibility rules.

## Comparing the learning curves

For each arm, plot the best score observed through evaluation n against n. Record the first n that clears a predeclared threshold. If a run ends without crossing, keep its full budget and mark it as a miss. Averaging only successful runs favors searches that sometimes get lucky.

For 24 generations with 192 settings per arm, each arm spends 4,608 trials. In the first run the adaptive arm found 97 positive scores and the uniform arm found one. The adaptive leader emerged by generation five. Over eight runs the corresponding totals were 123 and two. That concentration in the first run matters when budgeting another restart.

## What the counts can hide

An algorithm that finds a dense cluster of slight variants can win on positive counts while supplying very few independent ideas. Excluding prior draws also changes the population available to later arms.

Compare leader curves, first passage times and distinct profitable paths for equal evaluation counts. Disclose ordering when arms share an exclusion set. Repeat with new seeds and record wall time separately so caching in the second arm cannot masquerade as better proposals.

## Research value

0 + 3 + 0 + 1 — A uniform draw with the same trial budget is a standard control that shows how much the optimizer adds.

Reproducibility 2/2 — Compare the final scores and positive counts for eight pairs of searches. Run `python3 examples/optimizer/check.py`.

## Project evidence

- [Paired genetic and uniform search](../../cases/optimizer-grid.md)

## Related techniques

- [Separating a signal from passive exposure](../design/matched-controls.md)
- [Counting selection opportunities and stress reruns](../validation/trial-counts.md)
- [Reconstructing a genetic search from its parents](../optimization/tournament-breeding.md)
- [Genetic search, uniform sampling and the cost of screening out candidates](../../guides/optimizer.md)
