# Measuring overlapping agent work without double-counting time

A worker can launch a backtest, inspect another result and wait for the first process. Adding the durations of those activities overstates elapsed time. Counting the initial shell response as completion understates the simulation time.

## Keep an interval per activity

Link the launch, asynchronous acknowledgment, later polls and terminal output by task ID. Clip start and end to the reporting window. Keep unfinished work explicitly open. A worker that stops emitting text while its backtest runs is different from a worker waiting for a new assignment.

For each worker, sort its intervals by start and merge overlaps before summing duration. Repeat across workers for the elapsed time during which at least one was busy. Retain the sum of the worker totals separately as labor time. Neither quantity measures processor utilization.

## A two-worker trace

Worker A simulates from second 0 to 40 and reviews a result from 10 to 25. Worker B tests from 20 to 50. The activity durations sum to 85 seconds. A contributes 40 busy seconds and B contributes 30, so the team consumed 70 worker-seconds during 50 elapsed seconds. Average concurrency was 1.4. Removing A’s review alone would save no wall time if the simulation duration stayed fixed.

Use actual process exit timestamps where available. When the next wakeup supplies only an upper bound, label the interval estimated. Check short acknowledgment turns, a long-running child with no polling and a process that exits after the window. Report time spent on the release’s dependency chain separately before deciding which task to accelerate.

## Research value

2 + 2 + 1 + 0 — A parked agent can still own a running job. Interval unions separate concurrent work from the elapsed release clock.

## Project evidence

- [Reconstructing asynchronous job durations](../../cases/study-elapsed-work.md)

## Related techniques

- [Recovering research handoffs across agent rollouts](../swarm/rollout-coverage.md)
- [Benchmarking parallel sweeps with deterministic reductions](../optimization/worker-scaling.md)
- [Handing a proposal to a backtest worker without losing its identity](../swarm/trial-dispatch.md)
