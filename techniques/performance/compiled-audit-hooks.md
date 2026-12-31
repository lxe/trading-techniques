# Keeping audit instrumentation reusable across temporary workspaces

An audit can change the bytes of a strategy every time it runs. If the inserted code contains the absolute path to today’s temporary output, a content-based compiler cache misses even when the accounting logic is identical.

## Separate code from run inputs

Create one transformation for both the build step and the actual replay. Apply it to a private copy of the strategy. Require exactly one insertion point for each hook, and fail if a source change makes that ambiguous. Capture fills after normal order handling, record closing balances after the accounting update and emit the report when the replay finishes.

Pass the input and output locations to the compiled strategy at initialization. Prefer an explicit job configuration. With an environment-based interface, use a separate process for each concurrent job. Restore prior values in a cleanup block, including the distinction between absent and empty variables. Allocate a fresh destination for every attempt and validate the completed report before accepting it.

Compile the transformed source once before launching the workers. Hash the actual input data and configuration separately in each result record. Identical code can legitimately produce different reports.

## What the audit actually captured

The change moved two paths out of the generated source. The first located a distribution schedule read during strategy initialization. The second named the output containing fills, annual balances and financing totals. The collector recorded signed quantities, prices and fees on partial and completed fills, then accumulated exposures from closing holdings. The same transformation ran during compilation and again inside each worker’s temporary copy.

This detail matters when interpreting the reported speedup. The old collector explicitly selected interpreted execution. The new one enabled compiled execution, reused the transformed code and scheduled independent runs concurrently. Changing the path strings alone would have left the old collector on its interpreted route.

## Research value

2 + 3 + 1 + 1 — A temporary filename embedded in generated source can defeat every cache lookup, while shared runtime paths can silently mix results.

Reproducibility 1/2 — Compare the two recorded before-and-after timings for the combined changes. Neither isolates the cost of path handling.

## Project evidence

- [Temporary paths in generated audit code](../../cases/study-compiled-audit-hooks.md)

## Related techniques

- [Reusing unchanged compiled modules across strategy variants](../performance/incremental-module-cache.md)
- [Skipping order storage while preserving every account update](../performance/optional-order-trace.md)
- [Running independent lot histories in parallel](../performance/parallel-lot-replay.md)
