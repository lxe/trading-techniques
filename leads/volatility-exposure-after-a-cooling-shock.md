# Volatility exposure after a cooling shock

**Lead L111**

Implied volatility may remain elevated after realized equity volatility starts falling.

## Proposed rule

Using prior closes, require VIX at least 18 and at least four points above ten-day realized volatility, five-day realized volatility below 21-day volatility, and three-month divided by six-month implied volatility below 1.02. Test short VIXM or long SVXY and a separate equity allocation rule.

## Comparison

Compare continuous exposure, VIX alone and a 252-session delay. Separate periods around the inverse fund’s leverage change.

## Recorded result

Shorting medium-term volatility after shocks scored 0.35 Sharpe over 2015–2024 versus 0.48 after moving the signals back a year. Removing the five best months left 0.06. The equity timing variant scored 0.49 with a 15.6% drawdown.

## Research value

1 + 1 + 1 + 1 — The one-year shift and best-month exclusion undermine an apparent premium after volatility shocks.

## Project evidence

- [Volatility exposure after a spike begins to subside](../cases/study-volatility-cooling-filter.md)

## Related techniques

- [Volatility exposure after a spike begins to subside](../techniques/signals/volatility-cooling-filter.md)

## Sources

- [Volatility Expectations and Returns](https://ideas.repec.org/p/nbr/nberwo/28102.html)
- [Volatility Expectations and Returns](https://www.nber.org/papers/w28102)
