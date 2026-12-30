# Packing fixed decision and fill snapshots for repeated simulations

Pack fixed decision and execution observations into contiguous arrays when many simulations use the same schedule. Index by exchange session, checkpoint and instrument. Persist the exact axis labels, market snapshot version, adjustment convention and callback order. Invalidate the pack when any of these changes.

Store observed signal inputs, sizing price, first eligible execution quote and closing mark separately. Give each its own availability timestamp and validity mask. Keep distributions and corporate actions in an ordered event table. A missing fill quote or absent checkpoint on an early close must remain visible to the execution policy.

## Decision and fill ordering

At each checkpoint, expose only available signal and sizing fields. Compute the desired quantity from the current account, enqueue the order, then advance to its eligible fill. Apply funding checks, costs and the resulting cash and position changes before any later decision that depends on them.

Suppose the decision price at 10:30 is $50 and the next minute’s ask is $51. A $10,000 target produces a request for 200 shares. Filling it requires $10,200 before fees. Sizing against the future ask would request 196 shares and hide the funding shortfall. Perturb only the later quote and verify the original request is unchanged.

A fixed matrix of target weights works for exogenous decisions. A stop between snapshots needs finer data, and a target depending on actual fills needs a stateful loop. Reject unsupported scenarios explicitly. Compare a week of decisions and closing ledgers against a streaming reference, including a dividend and a missing quote. Permute columns together with their labels and verify the same results by instrument. Measure packing separately from warm replay.

## Research value

2 + 3 + 2 + 1 — Separating decision, sizing and execution snapshots preserves causality while removing repeat work.

## Project evidence

- [Packing fixed decision and fill snapshots for repeated simulations](../../cases/study-packed-market-replay.md)

## Related techniques

- [Testing that later prices cannot change submitted orders](../simulation/fill-perturbation.md)
- [Checking accelerated simulation against a reference](../simulation/differential-replay.md)
