# Caching compiled strategies by source dependency and toolchain

Reuse compiled code across runs when the source, dependencies and toolchain are unchanged. Compute a build key before importing the strategy. Runtime parameter values can share a binary only when they do not specialize the generated code.

1. Walk local imports recursively, including package initializers, generated inputs and any explicitly declared dynamic imports. If dependencies cannot be enumerated reliably, fingerprint the entire relevant source subtree or disable reuse.
2. Hash the sorted relative paths and file contents with unambiguous length boundaries. Include interpreter ABI, target architecture, compiler version, flags, dependency versions and source transformations. A timestamp and file size alone can miss edits.
3. Check the key’s manifest and verify every listed binary. On a miss, acquire a per-key lock and check again. Build from the fingerprinted input snapshot in a temporary directory on the same filesystem.
4. Validate the artifacts, write the completion manifest last and atomically publish the immutable directory. Record the loaded module paths and actual backend. On failure, either abort a strict run or explicitly label an interpreted fallback.

## Amortizing compilation

Suppose interpretation takes 4.0 seconds, a warm compiled replay takes 3.2 seconds and building takes 12 seconds. At 15 runs the savings equal the build cost. The sixteenth run makes the batch faster, assuming the same setup time otherwise.

Edit only an imported helper while preserving file size and modification time. The next run must use a new key. Also exercise a missing binary, an interrupted build and simultaneous workers requesting the same key. Compare each successful backend with the interpreted event trace and verify that the source tree stayed unchanged.

## Research value

2 + 2 + 1 + 1 — A changed import can silently leave an obsolete compiled strategy in service.

## Project evidence

- [Caching compiled strategies by source dependency and toolchain](../../cases/study-compiled-dependency-cache.md)

## Related techniques

- [Checking accelerated simulation against a reference](../simulation/differential-replay.md)
- [Matching the effective strategy configuration](../design/resolved-baselines.md)
