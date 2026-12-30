# Increasing mutation after a stagnant search block

Change the mix of new draws and descendants only at a fixed generation boundary. A search can stall because it keeps visiting the same behavior, because its best score stops improving, or because random sampling is doing better. Log these causes separately.

## A six-generation decision

In a six-generation block with 1,152 adaptive proposals, 800 new paths give 69.4% novelty. That crosses a 70% floor. Raise random injection from 20% to 50% and per-gene mutation from 18% to 35%. Either a score gain below 0.001 or losing to the control also triggered expansion. A later healthy block can restore normal settings.

At each boundary, compare cumulative leaders for both arms. Measure novelty against all previously seen paths, including earlier draws in the same block. The example uses strict inequalities. Exactly 70% new paths, a gain of exactly 0.001 and a tie with the uniform leader leave the next block at normal settings. Keep the objective and market snapshot fixed.

## Replaying the change

The apparent one-step mutation at the edge of a grid can wrap to the opposite extreme. A move from the smallest to the largest volatility floor is a global jump even when its index difference is coded as minus one.

Recompute every trigger from the previous block alone. Save the reason and the exploration fraction separately. Verify that no behavior from the next block influences the decision, and test an exactly tied leader and a block precisely on the novelty threshold.

## Research value

1 + 1 + 0 + 0 — A measured response to stagnation is useful mainly in adaptive searches.

## Project evidence

- [Parent selection and exploration controls](../../cases/optimizer-breed.md)

## Related techniques

- [Reconstructing a genetic search from its parents](../optimization/tournament-breeding.md)
- [Detecting distinct settings that produce the same return path](../optimization/path-deduplication.md)
- [Genetic search, uniform sampling and the cost of screening out candidates](../../guides/optimizer.md)
