# Sorting markets by the variability of realized volatility

This sort asks whether the stability of a market’s volatility carries information beyond its usual risk level. It compares the standard deviation of rolling volatility estimates with their mean. The ratio is dimensionless. A lower value describes steadier realized volatility even when day-to-day returns are large.

## Building the nested history

For each completed session, calculate the sample standard deviation of the last twenty-one daily simple returns and multiply by √252. At each month-end, take the sample standard deviation of the latest 126 such estimates and divide it by their arithmetic mean. The first full score needs 146 consecutive returns or 147 prices. Exclude nonpositive means, incomplete histories and stale settlements.

For an example with twelve markets, buy the four lowest scores and sell short the four highest. Resolve ties by instrument ID. Within each side normalize inverse latest twenty-one-day volatility to half the gross budget, skipping zero-volatility markets before ranking. Submit at the next available open and hold until the next monthly decision. Record both the selected group and the size assigned afterward.

## A rank reversal between two estimators

Market A has a mean annualized volatility of 12% and a standard deviation of volatility of three percentage points. Its score is 0.25. Market B averages 24% with the same three-point dispersion, giving 0.125. A low-volatility rule favors A while the stability rule favors B. If both sides are also sized inversely to return volatility, B can enter the preferred group and still receive a smaller dollar weight.

A near-zero denominator can exaggerate small changes in an illiquid series. Adjacent twenty-one-day estimates also share twenty observations. One extreme return influences a succession of estimates and can leave an abrupt footprint when it rolls out. The apparent number of volatility changes therefore exceeds the number of independent shocks.

Compare the sort against a volatility-level ranking on identical dates with identical sizing. Reassign the stability scores among assets as a placebo, then use lagged scores from the previous year. Inspect whether group membership tracks one asset class or a recurring contract roll. Report results separately for funds and futures.

## Research value

1 + 1 + 0 + 1 — An additional dispersion ranking depends on the chosen cross-section.

## Method reference

- [Cross-asset volatility of volatility · JFQA 53(4)](https://doi.org/10.1017/S0022109018000480)

## Project evidence

- [Sorting markets by the variability of realized volatility](../../cases/study-volatility-dispersion-rank.md)

## Related techniques

- [Separating a signal from passive exposure](../design/matched-controls.md)
- [Removing assets and shifting rebalance days](../validation/universe-ablations.md)
