# Proving what a Zig simulator reproduces at each layer

A speedup is meaningful only for the work the faster engine actually performs. Validate a native port in stages so a discrepancy can be assigned to arithmetic, state transitions or decision logic. Keep an independently executable reference for each stage.

## Three replay contracts

| Test | Frozen inputs | What the port must produce |
|---|---|---|
| Broker | Signed orders, reference quotes, fees and instrument conventions | Fill prices, fees, positions and cash after each execution |
| Account loop | Ordered sessions, corporate actions, market marks and target weights | Integer orders, funding decisions, rejected quantities and closing equity |
| Full strategy | Raw observations, strategy settings and initial state | Features, checkpoints and targets as well as the complete account trace |

Run each fixture first with the reference, then require a positively identified Zig backend. Test with logging enabled before measuring a summary-only path. Preserve the build flags, decimal conversion rules, input digest and number of active sessions. A native routine accepting a precomputed weight matrix can pass the second row even if the signal module has never run.

## Interpreting the order counts

A five-year archive of 4,496 orders can test a port’s arithmetic. If that archive supplies the requested quantity, the test has no power to detect a one-share sizing error. In a second run, supply target weights instead. Move a price just across a whole-share boundary and check that both engines now emit the same changed quantity. Finally remove the supplied targets and compare both decisions and executions.

Use a separate receipt for each dataset and engine pair. Comparing a Zig loop with Python on twelve years and a broker with cloud orders on five years cannot establish twelve years of end-to-end cloud parity.

## Research value

1 + 3 + 1 + 1 — Separating native execution from strategy decisions prevents a correct broker from certifying an untested loop.

## Project evidence

- [Native arithmetic, broker replays and the complete strategy loop](../../cases/zig-layers.md)

## Related techniques

- [Running a stateful multi-session replay in one Zig call](../performance/native-account-loop.md)
- [Checking accelerated simulation against a reference](../simulation/differential-replay.md)
- [Accelerating decimal accounting with scaled integers](../simulation/scaled-decimal-ledger.md)
