# Caching attribute access in compiled Python callbacks

In a compiled callback that repeatedly reads `bar.close`, cache how to find the attribute at that particular instruction. Each invocation still reads the current bar. This saves repeated attribute resolution when nearly every bar has the same type and layout.

## What an inline cache stores

For a fixed attribute name, record the exact receiver type, its nonzero type version and an access operation. A simple first implementation supports a known extension type with ordinary attribute lookup and a public numeric member at a fixed byte offset. Obtain the offset from the type’s member descriptor. Validate the field width and type. A C double must return a Python float when the surrounding code expects an object.

```text
if exact type matches and version is nonzero and unchanged:
    read this receiver at the cached offset
else:
    use normal lookup and refresh the entry if supported
```

Keep the cache scoped to the interpreter and the lookup site. A variable attribute name needs a name guard as well. For object slots, acquire an owned reference before returning and route unset slots through ordinary lookup. Preserve custom attribute hooks, properties and missing-attribute errors by falling back. Disable specialization on runtimes where the type version or layout cannot be checked safely.

## Checking changes in type and value

Pass two bars with closes of 101 and 102 through the same instruction. A cache of the first result returns 101 twice. Next, alternate with a proxy whose property divides an integer price by 100. Replace a descriptor on a mutable test class and check that the old access operation stops running. Compare returned values, exceptions and downstream decisions with ordinary lookup.

Measure cache hits and total callback time with this optimization toggled independently. One compiled strategy’s market callback took 1.11 seconds versus 1.85 seconds interpreted. Several compiler transformations were active together, so this timing cannot price the attribute cache alone.

## Research value

2 + 2 + 2 + 0 — Type-version checks protect cached member reads across class edits. The combined compiler benchmark leaves the gain from this change alone unknown.

## Project evidence

- [Specializing attribute reads inside compiled strategy callbacks](../../cases/study-guarded-attribute-cache.md)

## Related techniques

- [Caching compiled strategies by source dependency and toolchain](../simulation/compiled-dependency-cache.md)
- [Profiling the event loop by callback and opportunity](../simulation/callback-budget.md)
