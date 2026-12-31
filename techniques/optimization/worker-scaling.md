# Benchmarking parallel sweeps with deterministic reductions

Choose a fixed ledger and partition only the independent proposals. Initialize read-only market data before worker launch where the process model permits it. Keep result buffers private. Return a stable setting ID, metrics and counters, then sort by ID before comparing outputs. Include worker startup in the batch clock.

A 9,216-setting ledger took 14.60 seconds on one worker and 2.22 seconds on ten, with 1.38 seconds of preparation in each run. That is about 6.6 times faster for the sweep and 4.4 times faster including preparation. Both runs generated 39,141,661 orders and the same summary digest.

## Which clock explains the speedup

With fixed preparation time P and sweep time S(n) at n workers, end-to-end speedup is `(P + S(1)) / (P + S(n))`. In the example, even reducing the sweep to zero would cap the gain at 15.98 / 1.38, or about 11.6 times. At that point repeated preparation becomes the next target.

Completion order can affect tie-breaking or the next genetic population. Returning full order tables through a process pool can also change a compute benchmark into a serialization benchmark.

Check the exact ID set and per-setting outputs, including failures and ties. Run serially and in shuffled task order. Report throughput at several worker counts with preparation included and excluded, and record whether inner numerical libraries create additional threads.

## Research value

0 + 2 + 0 + 1 — A serial baseline shows when serialization and setup consume the expected parallel gain.

## Project evidence

- [Compiled replay and worker benchmarks](../../cases/optimizer-speed.md)

## Related techniques

- [Sharing a future-price perturbation across validation workers](../optimization/paired-store-workers.md)
- [Separating prepared replay speed from end-to-end latency](../optimization/prepared-replay.md)
- [Isolating sibling imports between strategy variants](../simulation/strategy-import-isolation.md)
- [Executing a complete candidate and cost matrix](../optimization/sweep-matrix.md)
- [Genetic search, uniform sampling and the cost of screening out candidates](../../guides/optimizer.md)
