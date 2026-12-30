# Removing a partial idle-cash limit

**Lead L198**

A fixed ceiling on access to idle funds can leave otherwise eligible intraday orders unnecessarily small.

## Proposed rule

Raise the sweep fraction to 1.00 so intraday sizing can use all available idle cash after other obligations. Keep the same target logic and preserve the overall funding limit.

## Comparison

Compare with the prior capped sweep, including a separate 2008 stress interval. Track unused cash and actual order sizes.

## Evidence limitation

The full idle-cash configuration recorded annualized growth of 27.32%, Sharpe of 2.567 and drawdown of 6.66%. The summary gave a combined result without separate evidence of intraday participation during the 2008 stress interval.

## Research value

1 + 1 + 0 + 0 — The sweep limit is explicit but the combined receipt cannot isolate its effect or confirm intraday coverage.

## Project evidence

- [Funding intraday trades with idle cash](../cases/sweep.md)

## Related techniques

- [Testing direction with inverted and delayed signals](../techniques/design/inverted-controls.md)
- [Computing funding trims on planned positions](../techniques/execution/projected-holdings.md)
- [Tracing settled funds through each purchase](../techniques/execution/settlement-replay.md)
- [Isolating the value of liquid reserves](../techniques/portfolio/cash-funding.md)
- [Testing a neighborhood around a cutoff](../techniques/validation/threshold-neighborhood.md)
