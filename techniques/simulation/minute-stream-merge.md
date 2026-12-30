# Merging sparse minute streams with scheduled callbacks

Advance a multi-asset replay to the earliest pending observation or scheduled action. Keep a cursor for each sorted input, including the schedule. Use event availability times on one clock. A small set of streams can use a direct minimum scan. For many streams, keep their current heads in a priority queue.

## Dispatch at a common timestamp

1. Select the earliest time across all nonempty sources. Drain every market observation available at that time and advance its cursor. Resolve duplicate revisions using the source sequence.
2. Update current marks and their observation times. Under a market-first convention, dispatch one combined data callback containing only the fresh instruments, then run tied scheduled handlers in stable registration order. Match the reference engine’s ordering if it differs.
3. Dispatch scheduled handlers even if no observations arrived. Consume each scheduled occurrence once. Stop at the horizon or when all streams and scheduled work are exhausted.

Suppose A has bars at 09:31 and 09:33, B at 09:31 and 09:32. Assign A mask 1 and B mask 2. The combined masks are 3, 2 and 1. A 09:32 rebalance sees B fresh and A’s mark one minute old. A 09:34 scheduled exit still runs with fresh mask zero. Whether it can fill depends on the separate freshness policy.

A transient bar object can be reused across callbacks if retained history copies its scalar fields. Reverse the input stream order and compare the callback trace with a sorted-union reference. Check freshness ages, tied actions and saved historical values after the final update.

## Research value

1 + 2 + 1 + 0 — Merging asynchronous bars incorrectly can reveal another instrument’s future price.

## Project evidence

- [Merging sparse minute streams with scheduled callbacks](../../cases/study-minute-stream-merge.md)

## Related techniques

- [Testing history queries at the decision clock](../data/history-boundary.md)
- [Checking accelerated simulation against a reference](../simulation/differential-replay.md)
