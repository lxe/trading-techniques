# Stability of realized volatility across assets

**Lead L076**

Variation in risk itself may carry a premium beyond the level of volatility.

## Proposed rule

Compute rolling 21-day realized volatility and divide its trailing 126-day standard deviation by its mean, requiring 100 valid observations. On the tenth session of each month buy the lowest and sell the highest third with matched risk. Size whole units from the prior close and execute at the open.

## Comparison

Compare a 60-day volatility-level sort and repeat at doubled trading costs.

## Recorded result

The 12-year low-versus-high volatility-instability trade returned negative Sharpe ratios in both funds (−0.101) and futures (−0.458). A futures variant that reversed the ranking reached +0.317. None of the paired 95% intervals excluded zero.

## Research value

1 + 2 + 1 + 1 — Reversing the futures sort produced a positive estimate, but every paired interval still spanned zero.

## Project evidence

- [Sorting markets by the variability of realized volatility](../cases/study-volatility-dispersion-rank.md)

## Related techniques

- [Sorting markets by the variability of realized volatility](../techniques/signals/volatility-dispersion-rank.md)

## Sources

- [Unknown Unknowns: Uncertainty About Risk and Stock Returns](https://ideas.repec.org/a/cup/jfinqa/v53y2018i04p1615-1651_00.html)
- [Unknown Unknowns: Uncertainty About Risk and Stock Returns](https://doi.org/10.1017/S0022109018000480)
