# Smoothing transitions in macro risk exposure

**Lead S4892**

Small changes in a daily exposure multiplier may create unnecessary turnover.

## Proposed rule

Apply exponential smoothing over three, five or ten sessions. Compare a symmetric tolerance band with a rule that reduces exposure promptly but restores it more slowly.

## Comparison

Use faster restoration as the opposite control. Measure both 2010–24 and 2015–24 against an immediate response to the original multiplier.

## Recorded result

Smoothing and tolerance bands reduced 2015–24 macro Sharpe from 1.337 to 1.268–1.329. The opposite control, restoring risk quickly, reached 1.339.

## Research value

1 + 2 + 1 + 1 — Fast risk restoration narrowly beats the baseline while symmetric smoothing loses.

## Related leads

- [Gradual exposure cuts as stress rises](gradual-exposure-cuts-as-stress-rises.md)
- [Volatility curve inversion as an additional warning](volatility-curve-inversion-as-an-additional-warning.md)
