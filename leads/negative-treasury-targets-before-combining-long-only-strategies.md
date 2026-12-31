# Negative Treasury targets before combining long-only strategies

**Lead W108B**

When a portfolio cannot hold a short Treasury position, clipping negative targets before adding other strategies can change the resulting long exposure.

## Proposed rule

On calendar days three through seven, retain the signed target from the early-month Treasury rule until the slower bond signal has been calculated. Compare imposing the long-only floor on each strategy separately with imposing it once on the sum. Keep inverse-fund substitution disabled in this comparison.

## Comparison

For example, a negative 4% Treasury request and a positive 6% request leave a 2% long after netting. Clipping the first request to zero before combining instead gives 6%. Count dates on which both requests occur and compare the cash left after fills.

## Evidence limitation

The reported reserve and inverse-fund tests concern funded positions. They do not isolate whether an unfilled negative target should reduce a later positive target. That choice remains unresolved in the available comparison.

## Research value

2 + 2 + 1 + 0 — The example exposes a four-point allocation difference created entirely by the order in which limits and signal combination are applied.

## Related techniques

- [Combining opposite index targets before routing the hedge](../techniques/portfolio/opposite-proxy-netting.md)

## Related leads

- [Two-sided Treasury calendar flow](two-sided-treasury-calendar-flow.md)
- [Combining Treasury futures carry with bond trend signals](combining-treasury-futures-carry-with-bond-trend-signals.md)
