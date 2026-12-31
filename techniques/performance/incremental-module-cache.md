# Reusing unchanged compiled modules across strategy variants

A strategy build has two identities. The complete input set determines which modules belong together. The inputs to each compiler invocation determine whether that module’s binary can be reused. Keeping both keys avoids rebuilding a whole strategy whenever a patch changes one helper.

## A two-level lookup

Compute the whole-strategy key and check its manifest first. On a miss, create a new staging directory. For each module, hash the logical module name, source bytes, code generator and transformation versions, interpreter and extension ABI, compiler, effective flags and target CPU features. Include generated headers and any dependency whose contents can change the emitted code. Reuse across sibling edits is sound only if those siblings are resolved at runtime.

Compile misses in private staging files and publish each completed binary under its module key. Use independent temporary names for concurrent builders. Publish the strategy manifest only when every expected artifact is present.

## A cache hit can share process state

Two variants can have identical compiled entry modules and different helpers. In the Linux implementation, hard-linking one cached extension into both directories gave the files the same device and inode. The dynamic loader reused a library instance, so the second variant could see the first variant’s Cython globals. Different paths and identical file hashes were both expected. Neither detected the shared state.

Copy each hit into the variant directory under a temporary name, then rename it into place. For existing cache entries, record which directory first loaded each device and inode pair. If a different directory reuses one, rebuild in isolation or fall back to the interpreter and record that fallback. A successful interpreted result does not establish compiled isolation.

## Measuring the patch path

Build ten independent modules, change one helper and count compiler invocations on the second build. Expect one compilation and nine reuses, then zero compilations on an exact repeat. Confirm the new helper changes an observable decision and compare the patched strategy with an interpreted replay. Next, alter an inlined dependency and require all consumers to rebuild.

Report elapsed time for each phase. One large generated file can dominate the critical path even when nine smaller siblings hit the cache.

## Research value

2 + 3 + 1 + 1 — Separating build identity from module identity preserves dependency checks while eliminating redundant compilation across nearby variants.

## Project evidence

- [A single helper edit in a multi-module strategy](../../cases/study-incremental-module-cache.md)

## Related techniques

- [Caching compiled strategies by source dependency and toolchain](../simulation/compiled-dependency-cache.md)
- [Reducing generated callback size by sharing uncommon paths](../performance/inline-code-footprint.md)
- [Isolating sibling imports between strategy variants](../simulation/strategy-import-isolation.md)
