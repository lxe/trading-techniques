# Testing a boundary winner against removal and excess exposure

Test whether a parameter at the edge of a grid represents a useful interior choice or simply rewards removing an exposure. If lower targets keep winning, compare a smaller positive target with explicit removal and an oversized control. Keep the account, trading dates and reallocation of unused funds fixed.

## A risk target that also acts as a floor

For each active allocation, multiply its normal weight by `target / max(measured_volatility, target)`. Use annualized decimals on both sides. Estimate volatility only from completed sessions. Treat missing history separately. This rule caps the multiplier at one for positive targets.

A portfolio holds a defensive asset through four code paths. At a 20% volatility estimate, an 8% target gives a multiplier of 0.4. At 5% estimated volatility a denominator floored at the target gives one. This simultaneously changes risk sizing and the point where scaling stops. A single zero numerator in the usual formula can encounter a zero floor. Use an explicit zero allocation in all four paths instead.

If both removal and oversizing worsen stress losses, some positive exposure helped on that history. Several interior settings may still be practically indistinguishable.

## Attribution across branches

A promising boundary can reflect an untested preference for removing the asset. Changing a cap, target and floor together also prevents attribution to any one of those edits.

Verify zero resulting exposure in the removal arm, track how freed capital is reinvested and preserve each branch’s activation dates. Compare neighboring settings across eras and costs. Declare how the chosen setting will be evaluated before examining later observations.

## Research value

2 + 2 + 1 + 0 — An apparent optimum at the edge may be a preference for removing the exposure.

## Project evidence

- [Testing a boundary winner against removal and excess exposure](../../cases/study-endpoint-falsifiers.md)

## Related techniques

- [Testing a neighborhood around a cutoff](../validation/threshold-neighborhood.md)
- [Measuring the interaction between two portfolio changes](../optimization/factorial-interaction.md)
- [Scoring insurance separately from growth](../validation/risk-objective.md)
