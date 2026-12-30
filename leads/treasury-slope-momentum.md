# Treasury slope momentum

**Lead L083**

A curve spread may trend even when directional duration risk is small.

## Proposed rule

Form a long shorter-maturity and short longer-maturity Treasury spread using lagged 60-day inverse volatilities normalized to unit gross. On the tenth monthly session normalize 63-, 126- and 252-session spread moves by horizon risk. Apply tanh to their mean divided by 1.5 and scale to 4% annual risk.

## Comparison

Compare fixed steepeners and flatteners. Check actual sensitivity to parallel yield changes because volatility matching need not neutralize duration.

## Recorded result

In the twelve-year total-return check, the short-end versus thirty-year curve trade scored −0.012 Sharpe and the ten- versus thirty-year version −0.018. The five- versus thirty-year proxy reached only 0.098. The ten-year version trailed a static steepener by 0.027.

## Research value

1 + 1 + 1 + 1 — Timing the ten- versus thirty-year spread trailed a static steepener and other maturity choices offered little improvement.

## Project evidence

- [Following the trend of a Treasury maturity spread](../cases/study-curve-spread-trend.md)

## Related techniques

- [Following the trend of a Treasury maturity spread](../techniques/signals/curve-spread-trend.md)

## Sources

- [Carry](https://ideas.repec.org/a/eee/jfinec/v127y2018i2p197-225.html)
- Yield Curve Premia · `src-c1be03ff0c79`
