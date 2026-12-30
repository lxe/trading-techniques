# Profiling the event loop by callback and opportunity

Profile a fixed replay by measuring how often each callback ran and how much wall time it consumed. Record a monotonic timestamp at store load, initialization, loop entry and completion. Inside the event loop, record elapsed time and call counts by scheduled handler and market-data callback. Count delivered bars, eligible decisions, history queries and resulting orders as separate measures of work.

For a single-threaded loop, use a stack of active timers. Subtract child time from the parent when reporting exclusive costs. A history lookup inside a scheduled rebalance contributes to the rebalance’s inclusive cost. Summing both inclusive values would charge the lookup twice. Buffer measurements in memory to keep file writes out of the hot path.

## Bounding the speedup

Suppose a 25-second loop spends 19 seconds in market callbacks and five more in disjoint scheduled handlers. Eliminating all remaining framework work could save at most one second. Break down the 19 seconds by predicate and count how often each expensive routine runs per eligible decision. Before skipping calls that never submit an order, check whether they update state needed later.

Use the profiler to locate work and independent uninstrumented runs to time the change. Pin the same workload and worker count, separate cold preparation from warm execution and report repeated timings. Compare subscription coverage, callback counts and the ordered decision trace. An optimization that drops the last session can look faster while changing the experiment. Force a slow callback once to verify a timeout cannot publish a partial result as complete.

## Research value

0 + 2 + 0 + 1 — Measuring callback counts isolates work that scales with every market event.

## Project evidence

- [Profiling the event loop by callback and opportunity](../../cases/study-callback-budget.md)

## Related techniques

- [Checking accelerated simulation against a reference](../simulation/differential-replay.md)
- [Counting decisions a rule actually changes](../design/intervention-counts.md)
