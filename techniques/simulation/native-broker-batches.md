# Batching independent fill calculations across a native boundary

Batch fill calculations when the price, quantity and eligibility of every row are known before the first result returns. One native call can then replace many interpreter crossings. If one sale funds the next purchase, advance the account between calls or move the ordered account loop into native code.

## Buffer contract

Use an explicit schema shared by the wrapper and compiled function. For example, use contiguous 64-bit floating arrays for prices, signed 64-bit integers for whole-unit quantities and unsigned bytes for liquidity classes and roll flags. Fractional quantities need an agreed scale. Keep a parallel order ID array and preallocate output prices, fees and per-row status codes.

Validate shapes, lengths, scalar widths, strides and the range of the count argument before passing pointers. Check required prices for finiteness and enforce the quote policy. Handle an empty batch without dereferencing buffers. Keep source and destination arrays alive until the call returns. A failed row must never post an uninitialized output as a fill. Convert successful outputs into the ledger’s declared decimal units at the same boundary as the scalar implementation.

## Measuring the crossover

For 100,000 independent orders, batches of 1,000 reduce 100,000 calls to 100. Measure input packing, native execution, output conversion and total time over several batch sizes. Strided arrays may need copies that dominate small jobs.

Randomly permute rows, invert the permutation using order IDs and compare every result with scalar execution. Include short sales, locked quotes, roll tags and fee boundaries. Deliberately pass a mismatched array length and check rejection before crossing the native boundary.

## Research value

2 + 2 + 1 + 0 — Batch execution can bypass ordering constraints when several orders compete for cash.

## Project evidence

- [Batching independent fill calculations across a native boundary](../../cases/study-native-broker-batches.md)

## Related techniques

- [Checking accelerated simulation against a reference](../simulation/differential-replay.md)
- [Separating spread, slippage and borrow](../execution/cost-ladder.md)
