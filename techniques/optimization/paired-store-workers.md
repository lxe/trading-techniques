# Sharing a future-price perturbation across validation workers

A causality test often runs the same history twice for every configuration. One copy contains the reference feed. The other changes only values that arrive after a cutoff. Preparing that second history separately in every worker wastes memory and risks testing slightly different interventions.

Construct the changed arrays once. Copy each column that will be modified before writing, freeze both versions, then share the unchanged time offsets and security maps. Verify the unchanged prefix and require at least one changed value after the cutoff. Keep the full future arrays visible to both simulators even when the simulation ends at the cutoff. Trimming them before the reader runs can hide a forward read.

On a host that can safely fork a single-threaded parent, prepare data and compiled code before creating the pool. On spawn-based hosts, pass read-only file descriptors or reopen immutable mapped arrays. Give every job fresh strategy, broker, order and indicator state.

For each configuration schedule a compiled run, an interpreted run and a matched original/perturbed pair ending at the cutoff. Record the exact comparison each job supports. Compare the first two for implementation differences and the second pair for sensitivity to future data. Include a deliberately forward-reading test strategy so an ineffective perturbation fails the harness.

Run the jobs in reverse order and compare both input fingerprints after completion. A writer that modifies the reference through an array view can make the two copies agree for the wrong reason.

## Research value

2 + 3 + 1 + 0 — Sharing the intervention across configurations makes its coverage testable independently of each worker and avoids a full copy per job.

## Project evidence

- [One perturbed history for a matrix of release checks](../../cases/study-paired-store-workers.md)

## Related techniques

- [Benchmarking parallel sweeps with deterministic reductions](../optimization/worker-scaling.md)
- [Testing that later prices cannot change submitted orders](../simulation/fill-perturbation.md)
- [Generating reversible source variants for backtest sweeps](../simulation/variant-isolation.md)
