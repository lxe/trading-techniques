# Funding intraday entries from interest-bearing cash

**Lead L189**

Selling and repurchasing a reserve fund around each trade can consume the expected benefit of intraday entries.

## Proposed rule

Hold eligible idle cash in an interest-bearing balance instead of a Treasury fund. Use it for long QQQ trades capped at 15%, 20% or 25%. Model a yield shortfall of 50 bp annually.

## Comparison

Compare the two executions against a four-execution reserve-funded round trip. Check the result together with inverse-fund positions and under higher costs.

## Recorded result

Over 408 trades in 2015–24, the 25% cap and a 50 bp cash-yield discount added 0.097 to baseline Sharpe and 0.057 at triple costs. The 15% cap added 0.057 and 0.032 respectively.

## Research value

3 + 3 + 2 + 1 — Eliminating two reserve trades per round trip outweighed a modeled cash yield penalty even at triple costs.

## Project evidence

- [Funding intraday trades with idle cash](../cases/sweep.md)

## Related techniques

- [Testing direction with inverted and delayed signals](../techniques/design/inverted-controls.md)
- [Computing funding trims on planned positions](../techniques/execution/projected-holdings.md)
- [Tracing settled funds through each purchase](../techniques/execution/settlement-replay.md)
- [Isolating the value of liquid reserves](../techniques/portfolio/cash-funding.md)
- [Testing a neighborhood around a cutoff](../techniques/validation/threshold-neighborhood.md)
