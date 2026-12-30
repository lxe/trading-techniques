# Scaling leverage with the allocation to risky assets

**Lead L191**

A portfolio might benefit from increasing borrowing only when its existing signals already favor risky assets.

## Proposed rule

For a risk-on fraction between zero and one, set exposure to one plus 0.40 times that fraction. Keep financing and margin constraints active.

## Comparison

Compare with fixed exposures of 1.25 and 1.40 times capital and a reversed schedule.

## Recorded result

The development screen beat fixed 1.25 exposure by 0.010, 0.019 and 0.027 Sharpe at three cost levels. A later design review retired the dynamic rule in favor of fixed exposure.

## Research value

1 + 2 + 1 + 1 — A gain against fixed 1.25 exposure leaves a choice of benchmark that mattered when the design was reviewed.

## Project evidence

- [Dynamic exposure multiplier retired after audit](../cases/leverage.md)

## Related techniques

- [Tracing repeated use of a risk multiplier](../techniques/portfolio/risk-stacking.md)
- [Scaling exposure as sector correlations rise](../techniques/signals/correlation-brake.md)
- [Counting selection opportunities and stress reruns](../techniques/validation/trial-counts.md)
