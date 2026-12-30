# Executing a complete candidate and cost matrix

Before launching workers, write one row for every intended combination of strategy, cost and repeat. Use the tuple as the result key. Include an unchanged baseline, placebo and neighboring thresholds at each cost.

Thirty named settings at three cost levels yield 90 jobs. A recorded development sweep used 16 workers and took 22.81 seconds. Its grid included a threshold scan at one weight followed by a weight scan at one threshold. That cross shape estimates two slices of a surface. It does not resolve the whole interaction surface.

## Recovering an interrupted sweep

A result map keyed only by candidate name lets the last completed cost tier overwrite the others. Selecting a favorite before slower stress runs finish also makes worker scheduling part of the selection rule.

Write a temporary result per key and atomically rename it after checking the resolved settings and input fingerprint. On restart, subtract the set of verified completions from the manifest. If one cell has two successful outputs, compare them before accepting either. A mismatch exposes nondeterminism or a reused key.

Compare expected and observed pairs as multisets, require the baseline at every cost and reject silent fallbacks to defaults. Test one deliberate task failure and recover that key without rerunning successful cells. Record the searched slices and untested combinations.

## Research value

0 + 2 + 0 + 1 — An expected key set catches incomplete runs and overwritten cost tiers.

## Project evidence

- [Joint overlay and sizing sweep](../../cases/optimizer-factor.md)

## Related techniques

- [Measuring the interaction between two portfolio changes](../optimization/factorial-interaction.md)
- [Benchmarking parallel sweeps with deterministic reductions](../optimization/worker-scaling.md)
- [Generating reversible source variants for backtest sweeps](../simulation/variant-isolation.md)
- [Genetic search, uniform sampling and the cost of screening out candidates](../../guides/optimizer.md)
