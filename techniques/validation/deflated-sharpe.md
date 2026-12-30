# Sensitivity of the deflated Sharpe ratio

Estimate how surprising a selected Sharpe ratio is after searching a family of alternatives. The deflated Sharpe ratio compares the selected return stream with a hurdle that rises as the number or dispersion of trials rises.

## Prepare comparable trials

Align net excess returns to the same dates, benchmark and sampling frequency. Include discarded alternatives. For each trial compute its per-period Sharpe as the sample mean divided by the sample standard deviation. Retain the selected trial’s Sharpe S, observation count T and standardized third and fourth central moments g₃ and g₄. Use ordinary kurtosis, where the normal distribution has value 3. Flag constant returns or inadequate samples rather than supplying a score.

Estimate σ from the cross-sectional standard deviation of the trial Sharpes. This is dispersion across trials, distinct from the selected trial’s return volatility. Keep all Sharpes in per-period units.

## Compute a hurdle and a sensitivity grid

Under a zero-mean null, use this expected-maximum approximation for each assumed effective trial count N greater than one. Φ is the standard normal cumulative distribution function, Φ⁻¹ its quantile function and γ approximately 0.57721566.

```text
h = σ × [(1 − γ) × Φ⁻¹(1 − 1/N) + γ × Φ⁻¹(1 − 1/(N × e))]
v = 1 − g₃ × S + (g₄ − 1) × S² / 4
deflated Sharpe probability = Φ((S − h) × sqrt((T − 1) / v))
```

Here e is the base of natural logarithms. For one prespecified trial set h to zero. Reject nonfinite inputs or nonpositive v. With S equal to h, the probability should be 0.5.

For 80 related moving-average rules, an illustrative grid uses N of 10, 40 and 80 and several defensible values of σ. Report the hurdle and probability in every cell. Similar strategies, unrecorded searches and serial dependence can all affect interpretation. The grid describes sensitivity to selection assumptions, not the probability of future profitability.

## Research value

2 + 2 + 1 + 1 — Selection and nonnormal returns materially change an apparent performance hurdle.

## Method reference

[Bailey and López de Prado, The Deflated Sharpe Ratio](https://davidhbailey.com/dhbpapers/deflated-sharpe.pdf)

## Project evidence

- [Trial counts and model selection audit](../../cases/selection.md)

## Related techniques

- [Counting selection opportunities and stress reruns](../validation/trial-counts.md)
- [Cross-validating the rank of a selected strategy](../validation/selection-ranks.md)
