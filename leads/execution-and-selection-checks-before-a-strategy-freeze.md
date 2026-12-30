# Execution and selection checks before a strategy freeze

**Lead L066**

Small trading frictions and uninvested cash can distort a comparison between a daily portfolio and an intraday extension.

## Proposed rule

Compare cash-fund caps of 55% and 95%. Test half, one and two basis points of cost and add a one-minute delay at one basis point. Vary stress-ramp widths across 0.20, 0.25 and 0.30.

## Comparison

Use paired 20-session circular blocks against daily-only returns, estimate selection sensitivity across the trial ledger and verify restart and quote-age checks before freezing parameters.

## Recorded result

The 2009–2026 sweep favored a 4% trading band among six widths from 2% to 8%, with a Sharpe ratio of 1.2284. At one basis point of trading cost the combined portfolio’s Sharpe fell from 1.561 to 1.477 when execution was delayed by a minute.

## Research value

1 + 2 + 1 + 1 — A one-minute delay reduced combined Sharpe even after the trading band had been tuned.

## Related techniques

- [Paired block intervals for incremental performance](../techniques/validation/paired-bootstrap.md)
- [Separating signal sampling times from execution latency](../techniques/validation/decision-clock-shifts.md)

## Related leads

- [Small residual cash allocations](small-residual-cash-allocations.md)
