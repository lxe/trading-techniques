# Volatility parity between dip trades

**Lead S4835**

Equal risk across two fund signals might reduce reliance on the more volatile instrument.

## Proposed rule

Weight the SPY and XLK daily pullback entries by the reciprocal of each fund’s own 20-day realized volatility. Preserve the original aggregate risk budget and entry conditions.

## Comparison

Compare fixed weights and a direct-volatility control that gives the more volatile fund more exposure. The inverse weights lost to the latter.

## Recorded result

Inverse 20-day volatility weighting reduced portfolio Sharpe by 0.0005–0.0040. Giving more weight to higher volatility instead added 0.0001.

## Research value

0 + 1 + 0 + 1 — The opposite volatility tilt wins by a negligible margin on two funds.

## Related leads

- [Capping individual equity dip positions](capping-individual-equity-dip-positions.md)
- [Volatility sizing for closing-range reversals](volatility-sizing-for-closing-range-reversals.md)
