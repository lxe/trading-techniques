# Minimum size for opening intraday positions

**Lead L061**

A fixed commission minimum can dominate the expected value of a tiny new trade.

## Proposed rule

When the instrument has no existing intraday position, divide the absolute proposed share change times price by equity. Suppress a new opening request below thresholds of 0.5%, 2%, 3% or 5% in separate runs.

## Comparison

Leave reductions and exits unrestricted. Compare avoided minimum charges with forgone gains and verify that small residual positions can still close.

## Recorded result

The order audit found that one sizing path filtered new exposures at 0.5% of equity while another accepted any nonzero quantity. When the first instrument consumed most available capacity, the second could receive just one to five shares.

## Research value

2 + 3 + 1 + 1 — Inconsistent minimums left one to five shares for the second order, pointing to a shared filter for openings that still permits exits.

## Related techniques

- [Modeling nonlinear commissions at the order level](../techniques/execution/commission-boundaries.md)

## Related leads

- [Suppressing small position adjustments](suppressing-small-position-adjustments.md)
