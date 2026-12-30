# Generating reproducible broker and portfolio tests

A differential test generates one sequence of events and sends it to two implementations. Keep the random generator outside both engines. Save the sequence as well as the seed so a later change in sampling code cannot erase a failure.

## Choose cases at discontinuities

Draw both signs of quantity, prices around a tick boundary, commissions just above and below the minimum, and cash within one fee of the requested order. Include zero positions, reductions, reversals and the last share in a lot. Generate individual fills first, then sequences across several symbols sharing one cash balance.

Under an explicitly adverse-only fill model, a buy cannot be cheaper than its reference price and a sale cannot be more expensive. Independently recompute cash as initial cash plus external flows minus the sum of signed quantities times execution prices minus fees. These checks can fail even when both engines return identical numbers.

## Reduce a failing sequence

Suppose the first difference follows a sale of B after two purchases of A. Remove all events after that sale. Delete the second A purchase and replay both engines. Keep the deletion only if the same differing field and branch remain. Continue simplifying symbols, prices and quantities. Preserve calendar boundaries and any required warmup. Commit the reduced fixture with its expected transitions and keep the original seed in the test log.

Report how many native comparisons actually ran. Distinguish an unavailable backend, a skipped test and a successfully matched case.

## Research value

2 + 3 + 1 + 1 — Independent invariants catch shared implementation mistakes that exact equality alone will miss.

## Project evidence

- [Randomized broker, account and strategy comparisons](../../cases/seeded-broker.md)

## Related techniques

- [Proving what a Zig simulator reproduces at each layer](../performance/zig-parity.md)
- [Testing portfolio conservation independently of the execution engine](../simulation/ledger-conservation.md)
- [Testing that later prices cannot change submitted orders](../simulation/fill-perturbation.md)
