# Skipping order storage while preserving every account update

A parameter sweep may only need daily equity, fees, exposure and order counts. Run the same execution kernel in both summary and audit modes. In summary mode omit the storage of per-order and per-decision rows while applying the full sequence of executions.

```text
on_fill(event):
    update cash, fees, positions and strategy state
    if trace is enabled:
        if count >= capacity: fail the audit
        trace[count] = event and post-fill state
    count += 1
```

Store the running count outside the optional trace. Decisions that consult earlier trades need their own persistent state, such as last execution time or remaining daily entries. Deriving that state from a disabled output buffer can silently change the simulation. Return a distinct unavailable status for an omitted history so an audit request cannot misread it as a day with zero trades.

## Sizing the audit buffer

Suppose there are at most two orders at each of 12 checkpoints, two more during liquidation and one for each of 19 instruments at rebalance. That gives 45 rows per session. At 12 eight-byte fields per row, 1,258 sessions require up to 5,434,560 bytes before copies or table conversion. Recompute the bound if a reversal becomes two orders or partial fills produce multiple rows. Check capacity before each native write. A count check after the call cannot prevent an out-of-bounds write.

Replay the same frozen settings with capture enabled and disabled. Compare every daily field, including cumulative counts, then reconcile the captured orders independently. Include a no-trade case, a reversal, an early close and a deliberately undersized buffer. For a selected finalist, rerun with capture enabled and require the same summary before investigating individual fills. Benchmark the two modes separately on identical settings and report peak memory as well as elapsed time.

## Research value

1 + 2 + 0 + 0 — Making history optional removes allocation and output costs while protecting order counts and fill-dependent state.

## Project evidence

- [Comparing full and summary replay outputs](../../cases/study-optional-order-trace.md)

## Related techniques

- [Benchmarking parallel sweeps with deterministic reductions](../optimization/worker-scaling.md)
- [Separating prepared replay speed from end-to-end latency](../optimization/prepared-replay.md)
- [Testing portfolio conservation independently of the execution engine](../simulation/ledger-conservation.md)
