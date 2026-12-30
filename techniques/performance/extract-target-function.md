# Reusing the strategy’s target calculation before order sizing

When testing many execution settings against the same daily allocation rule, isolate the part of the strategy that produces target weights. Running that part once per distinct signal configuration can remove expensive Python work from every subsequent account replay.

## Identifying the last reusable statement

Trace every input that reaches the target map, including calls through helper methods. A trailing return built from available market history can be shared. A drawdown throttle, cash reserve based on current positions or count of failed orders makes the affected calculation specific to the account. Move such logic into the replay loop or disable reuse.

Prefer an explicit function taking market history, current observations and signal parameters. For a frozen strategy that cannot be edited, a compiler can extract its prefix.

1. Verify the exact trusted source and helper versions. Parse the syntax tree and require exactly one matching routine and one top-level transition to sizing.
2. Copy the routine through the last assignment that completes the targets. Return the target map there. Reject ambiguous branches, earlier exits or unaccounted side effects. Compile with the same helper bindings as the original.
3. Run the prefix in a fresh market-only context. Advance warmup and session state in the original order. Append the completed daily bar only after the pre-close call. Copy the resulting weights into an immutable matrix.

## Detecting a hidden account dependency

Suppose a symbol receives a 20% target at a $50 mark. Accounts worth $10,000 and $15,000 request 40 and 60 shares respectively when flat. They may share the weight. If a reserve rule halves the weight only while a particular holding exists, sharing the 20% value now changes the second account’s instructions.

Record targets immediately before sizing in the original strategy. Compare every date and instrument with the extracted routine under different initial holdings, fees and adverse fills. Change a signal lookback and demand a fresh calculation. Change the source so the extraction point moves and require a safe rejection before replay.

## Research value

3 + 3 + 2 + 0 — Separating market-only targets from account-dependent sizing preserves feedback from fills while sharing costly strategy code.

## Project evidence

- [Extracting daily allocations from a frozen rebalance routine](../../cases/study-extract-target-function.md)

## Related techniques

- [Precomputing a feature panel for pre-close decisions](../simulation/causal-feature-panel.md)
- [Packing fixed decision and fill snapshots for repeated simulations](../simulation/packed-market-replay.md)
- [Separating prepared replay speed from end-to-end latency](../optimization/prepared-replay.md)
