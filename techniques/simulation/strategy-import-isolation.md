# Isolating sibling imports between strategy variants

Load each strategy variant with its own sibling modules. Changing only the entry file can leave a prior variant’s helpers in Python’s module cache. A fresh interpreter per variant provides a reference for checking a faster sequential worker.

## A sequential import context

Before loading a variant, enumerate local top-level module names, packages and their submodules. Save the current search path and matching entries in `sys.modules`. Remove those entries, install the selected build and source directories in priority order and invalidate import caches. Use a distinct entry-module name. Keep this context active through the last callback because imports may occur during execution.

In a `finally` block remove modules introduced under those names, restore the saved objects and restore the original path. Record the origin of every strategy module actually loaded. Validate compiled siblings against their source manifest. Use separate processes when native modules, global registries or concurrent threads can retain references outside this context.

## Detecting a stale import

Suppose directories A and B contain identical entry scripts importing a sibling’s target weight. Give A a target of 0.50 and B a target of 0.90. On $100,000 at $100 per share, ignoring buffers and fees, the first orders should be 500 and 900 shares.

Run A, B and A again in the same worker. Compare the three decision traces and module origins to independent fresh interpreters. Repeat with an initialization exception between runs and a compiled sibling present only in A. A second 500-share request in B should trigger inspection of the imported constant and its file before investigating the execution logic.

## Research value

2 + 2 + 1 + 1 — Cached module state can leak changes across candidate runs without visible errors.

## Project evidence

- [A single helper edit in a multi-module strategy](../../cases/study-incremental-module-cache.md)
- [Isolating sibling imports between strategy variants](../../cases/study-strategy-import-isolation.md)

## Related techniques

- [Reusing unchanged compiled modules across strategy variants](../performance/incremental-module-cache.md)
- [Matching the effective strategy configuration](../design/resolved-baselines.md)
- [Checking accelerated simulation against a reference](../simulation/differential-replay.md)
- [Generating reversible source variants for backtest sweeps](../simulation/variant-isolation.md)
- [Benchmarking parallel sweeps with deterministic reductions](../optimization/worker-scaling.md)
