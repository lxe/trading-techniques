# Cross-sectional dispersion after controlling for market volatility

**Lead S5363**

A dispersion signal may merely reproduce an existing market volatility control.

## Proposed rule

Estimate the dispersion of constituent returns over 20 sessions using historical membership. Divide the raw measure by 20-session realized SPY volatility and test both versions as equity risk filters. Specify how zero denominators are handled.

## Comparison

Inspect the correlation of raw dispersion with market volatility and repeat in earlier stress history. Compare the incremental effect with a market volatility rule alone.

## Recorded result

Raw dispersion correlated 0.80 with market volatility. Its apparent development improvement vanished after scaling. The normalized measure also hurt in the earlier period.

## Research value

2 + 3 + 1 + 1 — Removing a shared volatility component overturned the case for a new cross-sectional input.

Reproducibility 1/2 — The screening notes give portfolio Sharpe changes. Raw dispersion has multiple early configurations, so the early range is not a matched single estimate.

| Input | Development | 2008–2014 |
| --- | --- | --- |
| Raw dispersion | +0.056 | −0.078 to −0.021 |
| Relative dispersion | −0.017 | −0.055 |

## Related techniques

- [Scaling exposure as sector correlations rise](../techniques/signals/correlation-brake.md)

## Related leads

- [Cross-sectional dispersion and relative equity risk](cross-sectional-dispersion-and-relative-equity-risk.md)
- [Unusual joint sector returns](unusual-joint-sector-returns.md)
