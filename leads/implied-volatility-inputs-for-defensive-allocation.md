# Implied-volatility inputs for defensive allocation

**Lead L020**

Option prices may reveal rising risk before a trailing realized-volatility estimate responds.

## Proposed rule

Using prior closes, compare 20-day realized volatility with VIX/100, the larger of 10-day realized volatility and 85% of implied volatility, or an equal blend. Separately cut equity weight by 1.5–2.5 times the positive excess of VIX/VIX3M over one, retaining at least 25%.

## Comparison

Test a tail-risk z-score above 1.5 as a fourth stress vote, comparing two- and three-vote requirements.

## Recorded result

The inversion rule reduced 2008–2026 maximum drawdown from 14.3% to 11.4% at two basis points. Slopes of 1.5, 2 and 2.5 behaved similarly enough to warrant further study.

## Research value

1 + 1 + 1 + 1 — Only the inversion cut has clear support here, leaving the alternative volatility estimators unresolved.

## Related leads

- [Reducing equity when the volatility curve inverts](reducing-equity-when-the-volatility-curve-inverts.md)
