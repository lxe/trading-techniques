# Concentration of a stock trend in its final month

**Lead W095**

A six-month gain concentrated in the final month may reverse more often than a similarly sized gain spread more evenly over time.

## Proposed rule

Within positive trends, divide the last month’s return by the trailing six-month return. Compare otherwise similar stocks with high and low ratios. Define a minimum six-month gain before sorting because a denominator near zero can generate an extreme ratio without an unusual recent move.

## Comparison

Match six-month gain, fitted price slope and fit quality. Compare a penalty on the largest ratios with the original smooth-trend ranking and repeat after removing the most extreme recent gains.

## Evidence limitation

The proposed marginal test has no recorded outcome. A broad comparison of smooth and irregular paths would leave the effect of the final month unresolved.

## Research value

1 + 2 + 1 + 0 — The ratio isolates when a gain occurred but requires an explicit denominator rule to avoid ranking numerical accidents.

## Related techniques

- [Separating a signal from passive exposure](../techniques/design/matched-controls.md)

## Related leads

- [Smooth large-cap trends with a crash guard](smooth-large-cap-trends-with-a-crash-guard.md)
- [Excluding stocks with the largest residual daily gains](excluding-stocks-with-the-largest-residual-daily-gains.md)

## Sources

- Slope, Strength, and Retail Extrapolation · `src-a97a9873f4d6`
- [Price trend strength and retail extrapolation](https://www.quantitativo.com/p/slope-strength-and-retail-extrapolation)
