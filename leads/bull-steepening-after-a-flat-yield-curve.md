# Bull steepening after a flat yield curve

**Lead L074**

A falling short yield after an unusually flat curve may identify a distinct defensive regime.

## Proposed rule

After the 16:30 Eastern yield update require a trailing 252-day minimum ten-minus-two spread ≤25 bp, two-year yield down ≥15 bp over 21 days and slope up ≥10 bp. At 10:00 next session buy two-year against ten-year futures with 60-day volatility matching.

## Comparison

Exit if the yield change exceeds +5 bp, slope change falls below −5 bp or 63 sessions pass. Compare with an unconditional steepener.

## Recorded result

The steepener activated in 13 episodes, covering 7.6% of the sample. Its futures excess-return Sharpe of 0.203 turned into −0.081 with total-return bond funds that avoided continuous-contract roll jumps. The signal also failed to separate adequately from a one-year timing shift.

## Research value

2 + 3 + 2 + 1 — Only thirteen episodes supported the steepener, whose gain vanished in a fund proxy and lacked clear separation from shifted timing.

## Project evidence

- [Distinguishing front-end easing from a rise in long yields](../cases/study-bull-steepening-trigger.md)

## Related techniques

- [Distinguishing front-end easing from a rise in long yields](../techniques/signals/bull-steepening-trigger.md)

## Sources

- [US Treasury yield curve methodology](https://home.treasury.gov/policy-issues/financing-the-government/interest-rate-statistics/treasury-yield-curve-methodology)
- [Predicting U.S. Recessions: Financial Variables as Leading Indicators](https://www.nber.org/papers/w5379)
- [QuantConnect LEAN reader for the US Treasury yield curve](https://raw.githubusercontent.com/QuantConnect/Lean.DataSource.USTreasury/master/USTreasuryYieldCurveRate.cs)
- [Predicting U.S. Recessions: Financial Variables as Leading Indicators](https://doi.org/10.3386/w5379)
