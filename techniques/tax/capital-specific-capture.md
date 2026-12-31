# Replaying the strategy when capital changes the available trades

A smaller starting balance can disable a hedge that a larger portfolio uses. If that also changes the stock basket or releases cash for other positions, scaling a large portfolio’s tax lots produces a history the smaller portfolio could never have held.

## Resolving the execution policy

Before replay, map each capital level to the allowed instruments, allocation rules, funding limits and rounding policy. Identify groups that can share a proportional history. Require a separate simulation when a contract threshold, disabled component or nonlinear cost changes the orders. Record whether each result represents actual simulated fills for that configuration or a proportional scenario.

Keep every output of a replay together. When selecting a restricted history, switch its annual returns, opening balances, trades, year-end marks, financing and distributions as one unit. Recalculate both the proposed lot method and its comparator on that history. Carry the capture identity through the report so a chart cannot silently pair a new lot ledger with the original returns.

## A discriminating fixture

Supply a synthetic unrestricted history with a 25% annual return and a separate restricted history with 20%. Only the first includes a short hedge. For the restricted portfolio require 20% before modeled taxes and no hedge fills, borrowing or contract charges. The recorded regression used this distinction to check which history reached the reporting layer. It inspected the selected model label, pretax growth and contract list. It did not independently check every financing or distribution entry.

The branch depends on an alternate history being available. The implementation can fall back to proportional results if that history is absent. Retain the replay model alongside each displayed result so a missing simulation is visible.

## Research value

2 + 3 + 1 + 1 — Using the right starting capital still gives a misleading comparison when the simulated orders belong to a different eligibility policy.

Reproducibility 1/2 — Compare the two supplied annual returns with the figure required for the restricted scenario.

## Project evidence

- [An alternate fill history for a portfolio without a short hedge](../../cases/study-capital-specific-capture.md)

## Related techniques

- [Testing whether a futures substitution is executable](../tax/contract-feasibility.md)
- [Scaling a fixed lot history to test deferred loss accounting](../tax/proportional-lot-replay.md)
- [Running independent lot histories in parallel](../performance/parallel-lot-replay.md)
