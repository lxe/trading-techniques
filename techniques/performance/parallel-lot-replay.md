# Running independent lot histories in parallel

A trade history can support several lot-selection and instrument-classification scenarios. Each one needs its own chronological inventory. Parallelize across these scenarios while preserving the full event sequence within each worker. A sale in December may depend on a purchase months earlier and another purchase in January.

## Constructing the work list

Capture the fills, year-end prices, starting balances and financing inputs once per execution policy. Give each capture an immutable identity. Enumerate only the combinations that apply. For example, four portfolio variants with five accounting policies each produce 20 tasks. If each variant also has a restricted trade history supporting two policies, add eight tasks.

A worker receives the capture identity and accounting policy, creates fresh lot and deferred-loss state, and processes the entire history. Return the identity, policy, annual recognition records, unresolved adjustments and cost breakdown. Use a read-only shared capture or open it locally in each process. Bound worker count by memory as well as cores.

Reuse the completed ledger when varying downstream tax rates only if those rates cannot alter trading or lot selection. Include the capture identity in the result key. Otherwise an alternate history using the same matching rule can overwrite the primary result.

## Measuring elapsed time

The implementation used the same worker function for serial and parallel execution. The parallel path shared completed captures before starting the pool and returned the lot audit, carrying costs, displaced borrow and remaining borrow for each job. The parent then applied the available tax scenarios. This kept account simulation outside the lot stage.

The reported replay stage saved 3.90 seconds. The entire report saved 6.44 seconds. Treat the two timings as separate observations because the difference includes work outside the parallel stage. A matching final dollar amount alone cannot establish identical lot assignments.

## Research value

2 + 3 + 1 + 1 — The useful unit of parallel work is an entire lot history, with separate caches for different execution policies.

Reproducibility 1/2 — Divide the recorded serial duration by the parallel duration separately for the lot stage and the full report.

## Project evidence

- [Parallel accounting across 28 complete histories](../../cases/study-parallel-lot-replay.md)

## Related techniques

- [Replaying tax lot selection across accounting periods](../tax/lot-replay.md)
- [Replaying the strategy when capital changes the available trades](../tax/capital-specific-capture.md)
- [Benchmarking parallel sweeps with deterministic reductions](../optimization/worker-scaling.md)
