# Scaling Nasdaq breakouts with the prior twenty-session drawdown

**Lead L233**

A retreat from a recent peak might identify conditions favoring persistent intraday moves without needing an options feed.

## Proposed rule

Divide the previous QQQ close by the highest close over the last 20 completed sessions and subtract the ratio from one. Multiply the usual breakout target by 0.50 plus 25 times this drawdown, capped at 1.50. A 2% decline restores ordinary size. Keep the existing minimum prior VIX of 13.5.

## Comparison

Invert the ramp, remove the VIX cutoff, substitute SPY and test fixed 0.85 and 1.15 multipliers. A price drawdown does not directly measure option inventory.

## Recorded result

The ramp improved earlier stress results and the 2015–2024 comparison. Removing the volatility cutoff added about 500 fills and weakened results. A broad-market substitute also hurt all three intraday implementations.

## Research value

2 + 3 + 2 + 1 — A price-only proxy changed size without changing entry logic, yet dropping the separate volatility filter increased churn.

Reproducibility 1/2 — The reported unleveraged margin portfolio Sharpe changes compare the ramp with unchanged sizing. The earlier and later periods have different cost coverage.

| Period | Normal | Double | Triple |
| --- | --- | --- | --- |
| 2008–2014 | +0.110 | +0.174 | Unreported |
| 2015–2024 | +0.002 | +0.025 | +0.047 |

## Related techniques

- [Breakout bands by time of day](../techniques/signals/checkpoint-breakout.md)

## Related leads

- [Sizing intraday breakouts against the prevailing trend](sizing-intraday-breakouts-against-the-prevailing-trend.md)
- [Asymmetric intraday breakout bands and adaptive memory](asymmetric-intraday-breakout-bands-and-adaptive-memory.md)
