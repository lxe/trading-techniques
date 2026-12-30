# Reducing equity when the volatility curve inverts

**Lead L020B**

An inversion can flag a near-term stress episode before realized volatility catches up.

## Proposed rule

Use the prior close’s VIX divided by three-month VIX. Above one, subtract 1.5, 2 or 2.5 times the excess over one from the equity multiplier, with a floor of 0.25. At a ratio of 1.10 and slope two, keep 80% of the original exposure.

## Comparison

Keep the volatility estimator fixed and compare maximum drawdown and turnover against the unscaled portfolio.

## Recorded result

The inversion rule reduced 2008–2026 maximum drawdown from 14.3% to 11.4% at two basis points. Slopes of 1.5, 2 and 2.5 behaved similarly enough to warrant further study.

## Research value

1 + 2 + 1 + 1 — Three neighboring slopes produced similar drawdown relief, reducing the incentive to optimize the exact cutoff.

## Related leads

- [Implied-volatility inputs for defensive allocation](implied-volatility-inputs-for-defensive-allocation.md)
