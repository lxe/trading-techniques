# Running an independent shadow ledger inside the reference engine

Run a second implementation alongside the hosted engine when the market events cannot leave that environment. Feed both implementations the same observations in the same order. Only the reference is allowed to submit orders. The shadow owns its indicators, position ledger, pending orders and clock. Never copy the reference holdings into it after initialization.

## Four comparisons

1. At each checkpoint record session, event sequence, symbol, observation cutoff and feature values. Missing features need explicit representations.
2. Record each target, including an explicit decision to stay flat. Compare signed quantities before the fill price becomes available.
3. After each simulated fill compare price, fee, signed quantity, residual order, cash and position. Keep rejected and cancelled orders visible.
4. At the close compare marks for every held instrument, dividends, borrowing, holdings, cash and equity.

Use a deterministic field order, decimal representation and record delimiter. Accumulate each stream’s count, first differing field, mismatch count and digest separately. Export only permitted summary fields. Two empty streams with equal digests must fail any test that was intended to exercise trading.

## A staged run

Start with a month that includes a rebalance, a holiday and actual fills. Require a clean exit, nonempty expected streams and equality at every step before extending the period. For example, if 504 checkpoints agree and 21 targets agree but the third order differs, inspect fee calculation and fill timing before revisiting indicators. If a daily dividend differs despite identical trades, inspect the corporate-action clock.

This arrangement controls the feed. Run a separate comparison of independently reconstructed observations before attributing the same result to an offline data mirror.

## Research value

4 + 3 + 2 + 1 — Running a second simulator inside the reference engine holds the feed fixed. Separate digests of decisions, targets, orders and balances narrow down disagreements without exporting the feed.

Reproducibility 2/2 — Run `python3 examples/shadow.py` against the four hand-calculated streams. It models the comparison on synthetic events. The original hosted run is summarized separately.

## Project evidence

- [One month of diagnostics followed by five years of shadow comparison](../../cases/shadow-streams.md)

## Related techniques

- [Proving what a Zig simulator reproduces at each layer](../performance/zig-parity.md)
- [Binding a cloud build to the exact source bundle](../cloud/build-manifest.md)
- [Reassembling paged cloud logs without losing repeated events](../cloud/audit-log-pages.md)
