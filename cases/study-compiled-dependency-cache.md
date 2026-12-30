# Caching compiled strategies by source dependency and toolchain

**measured**

The benchmark report gives the timings used in the example for its twelve-year workload. Its compiler uses a stat-based memory shortcut, a source and toolchain digest, a build lock and a ready manifest. Runtime tests cover source immutability, cache reuse and fallback. The 19-run threshold is calculated from those reported timings.
