# Opening market arrays through a read-only memory map

A memory map lets each replay open a large local market store without decoding every array or copying the whole store into private memory. Build an uncompressed binary companion once when ingesting a verified snapshot. Keep the original archive available for recovery.

## Layout and lifetime

For each array in a fixed schema, write contiguous numeric values in row-major order. Pad the current byte offset to a 64-byte boundary with `(-offset) & 63` bytes. For example, three 64-bit values occupy bytes 0 through 23. Add 40 bytes of padding and start the next field at byte 64. Record each field’s offset, byte length, shape and dtype including byte order. Store the ordered symbol and session axes with the manifest.

Publish the binary and manifest together under one immutable snapshot version. Before opening a view, require a supported numeric dtype, the expected axes, nonnegative dimensions and the exact length `product(shape) × itemsize`. Reject overlapping spans and spans extending beyond the file. Construct a typed view such as `np.frombuffer(mapping, dtype=dt, count=n, offset=off).reshape(shape)`. Handle a zero-byte file separately. Keep the read-only mapping alive until every consumer, including native code holding pointers, has released its views.

## Measuring the work deferred to first use

One 559 MB store took a reported 0.67 ms to map versus 1,748 ms to load through the archive reader. Mapping establishes virtual addresses. The operating system can still fault in pages as the simulation touches them. Time opening, the first representative replay and a repeated replay separately. A full-file digest at each open changes what the first timer measures.

Compare every array with an archive decode, then try a truncated companion, swapped axes and a same-size source edit. Fall back to a verified source on failure. Replacing a file in place can invalidate existing readers even after they have checked its size.

## Research value

1 + 2 + 1 + 1 — Mapping a large snapshot removes repeated decoding, while the first replay reveals the remaining page reads.

## Project evidence

- [Opening a 559 MB store without archive decoding](../../cases/study-aligned-market-map.md)

## Related techniques

- [Invalidating binary market caches when inputs change](../data/market-cache-freshness.md)
- [Packing fixed decision and fill snapshots for repeated simulations](../simulation/packed-market-replay.md)
- [Separating prepared replay speed from end-to-end latency](../optimization/prepared-replay.md)
