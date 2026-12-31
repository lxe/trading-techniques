# Screening stocks for unstable realized volatility

**Lead W004**

A stock with an ordinary average level of risk may experience sudden shifts in risk that make a momentum position harder to size.

## Proposed rule

Calculate each stock’s realized volatility from five-minute returns within each session. Divide the standard deviation of the resulting daily estimates by their mean over 21 or 63 sessions. Rank lower ratios first. Test excluding the highest fifth from a stock momentum portfolio, both alongside and in place of a screen for unusually large positive returns.

## Comparison

Compare the variability ranking with a ranking on average realized volatility alone. The daily-data variant used nonoverlapping five- or ten-session volatility estimates within a 90-session history and also considered returns after subtracting market exposure.

## Recorded result

Across 140 daily-data simulations the filter reduced Sharpe by 0.036–0.095 in development and by 0.015–0.044 in the earlier period across four portfolio configurations. A separate next-open comparison using five-minute bars for 727 historical constituents reported Sharpe ratios of −0.19 and 0.21. Drawdown deepened by 87–109 basis points.

## Research value

1 + 2 + 1 + 1 — The intraday comparison checks whether the rejection depended on coarse daily estimates of changing risk.

## Related techniques

- [Sorting markets by the variability of realized volatility](../techniques/signals/volatility-dispersion-rank.md)

## Related leads

- [Stability of realized stock volatility](stability-of-realized-stock-volatility.md)
- [Stability of realized volatility across assets](stability-of-realized-volatility-across-assets.md)

## Sources

- [Unknown Unknowns: Uncertainty About Risk and Stock Returns](https://doi.org/10.1017/S0022109018000480)
