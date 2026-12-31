# Volatility control using feedback from managed returns

**Lead W083**

A target based only on asset volatility ignores how often the portfolio hit its sizing constraints. Realized volatility after sizing can feed back into the next target.

## Proposed rule

Estimate exponentially weighted volatility for the managed strategy and its underlying asset separately. Compute the logarithm of managed volatility divided by target. Multiply by negative gain, clip to fixed limits, then smooth with 80% or 90% weight on the prior feedback state. Multiply target over asset volatility by the exponential of that state and cap leverage. Lag estimates before each decision.

## Comparison

Test gains of 0.5, 1 and 1.5 separately for equity, crypto and duration. Invert feedback and inspect rebounds when the managed strategy was previously underinvested.

## Recorded result

Equity-only feedback helped all twelve development comparisons. Crypto Sharpe fell 0.016 to 0.060. The equity improvement fell below 0.010 in three models without 2020 and failed to beat inverted feedback in three earlier stress comparisons. The rule remained provisional.

## Research value

2 + 3 + 2 + 1 — Applying the same controller to different exposures revealed where tracking volatility suppressed useful upside.

Reproducibility 1/2 — These are reported equity-only portfolio Sharpe changes at gain one and 90% smoothing in development. They do not measure tracking error directly.

| Funding | Normal | Double | Triple |
| --- | --- | --- | --- |
| Cash | +0.017 | +0.014 | +0.020 |
| Limited margin | +0.039 | +0.028 | +0.027 |
| Margin at 1.0× | +0.020 | +0.012 | +0.023 |
| Margin at 1.4× | +0.019 | +0.015 | +0.014 |

## Related techniques

- [Tracing repeated use of a risk multiplier](../techniques/portfolio/risk-stacking.md)

## Related leads

- [Volatility targeting with ranges and overnight gaps](volatility-targeting-with-ranges-and-overnight-gaps.md)
- [Downside-only crypto volatility sizing](downside-only-crypto-volatility-sizing.md)

## Sources

- [Volatility Managed Portfolios](https://doi.org/10.1111/jofi.12513)
- [Single-asset adaptive leverage and feedback control for target volatility](https://arxiv.org/abs/2603.01298)
