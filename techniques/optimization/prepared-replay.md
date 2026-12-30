# Separating prepared replay speed from end-to-end latency

Separate three clocks when benchmarking a simulator. A researcher waiting for the first result pays initialization costs, whereas a search running thousands of replays can reuse the same market preparation.

| Timing | Start | Stop |
|---|---|---|
| First result | New process with compiler state recorded | First complete run |
| Prepared replay | Fresh account on an existing market snapshot | Daily and order tables available |
| Parameter sweep | First candidate dispatched | Last summary collected and ordered |

One seven-year test took 1.04 seconds for a first compiled result with an already built library. Prepared repeats had a median of 3.37 milliseconds, compared with 3,513 milliseconds for the earlier Python path. Both wrote equivalent daily and order CSVs for 1,755 sessions and 6,065 orders. Serialization for verification fell outside the timed region.

## Cache boundaries

Quoting the warm number for a changed daily rule hides feature reconstruction. Quoting the batch rate for an interactive order audit hides table construction. A stale cache can be spectacularly fast.

Include compiler state, sample counts, output type and cache conditions in the benchmark. Change one feature dependency and verify recomputation. Compare daily and order output on identical inputs before attributing improvement to a faster implementation.

## Research value

1 + 3 + 1 + 1 — Separating preparation from replay identifies the cost that repeated trials can actually avoid.

## Project evidence

- [Compiled replay and worker benchmarks](../../cases/optimizer-speed.md)

## Related techniques

- [Precomputing a cheap overlay for candidate generation](../optimization/overlay-screen.md)
- [Checking accelerated simulation against a reference](../simulation/differential-replay.md)
- [Benchmarking parallel sweeps with deterministic reductions](../optimization/worker-scaling.md)
- [Genetic search, uniform sampling and the cost of screening out candidates](../../guides/optimizer.md)
