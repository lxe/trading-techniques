# Inverse Nasdaq exposure for an intraday strategy

**Lead L194**

An inverse fund can represent a bearish Nasdaq signal when the portfolio trades only long positions.

## Proposed rule

Pair long QQQ entries with purchases of PSQ for the opposite direction under the same idle-cash funding model. Treat PSQ as its own instrument with distinct working orders and holdings.

## Comparison

Compare against the long-only rule. Reconcile simultaneous orders and prevent a new direction from spending cash still tied to the prior trade.

## Evidence limitation

The combined configuration with PSQ, inverse bond and equity funds, and idle-cash funding recorded Sharpe of 2.505 and drawdown of 6.69%. The summary did not isolate the incremental effect of PSQ.

## Research value

2 + 2 + 0 + 0 — The inverse Nasdaq mapping is operationally useful but its result bundles several other changes.

## Project evidence

- [Funding intraday trades with idle cash](../cases/sweep.md)

## Related techniques

- [Testing direction with inverted and delayed signals](../techniques/design/inverted-controls.md)
- [Computing funding trims on planned positions](../techniques/execution/projected-holdings.md)
- [Tracing settled funds through each purchase](../techniques/execution/settlement-replay.md)
- [Isolating the value of liquid reserves](../techniques/portfolio/cash-funding.md)
- [Testing a neighborhood around a cutoff](../techniques/validation/threshold-neighborhood.md)
