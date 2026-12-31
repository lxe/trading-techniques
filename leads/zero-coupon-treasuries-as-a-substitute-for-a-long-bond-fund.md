# Zero-coupon Treasuries as a substitute for a long bond fund

**Lead W018B**

A zero-coupon bond fund can provide more interest-rate sensitivity per dollar than a coupon-paying fund. Replacing one dollar with one dollar changes the risk as well as the instrument.

## Proposed rule

Keep the Treasury signal unchanged. When it calls for long duration, replace TLT with EDV. Scale the original weight by trailing TLT volatility divided by trailing EDV volatility, using the same completed window. Retain unused funds in the existing reserve and keep the negative-duration implementation unchanged.

## Comparison

Run an equal-dollar substitution separately. Compare the slow carry allocation with the month-end duration trade. Report the effect on the full portfolio because stronger convexity on a single position may be redundant alongside other crisis exposures.

## Recorded result

The volatility-matched substitution lowered portfolio Sharpe by 0.018 at double costs and helped in four of nine years. The equal-dollar change helped in three years and increased drawdown by 21 basis points. A separate month-end comparison reduced Sharpe by 0.016 in development and 0.156 in the earlier stress period.

## Research value

2 + 2 + 2 + 1 — A more capital-efficient rate exposure did not improve either use of the bond allocation. Matching volatility prevents a simple increase in duration from receiving credit for a vehicle change.

## Related techniques

- [Separating replacement value from reducing incumbent exposure](../techniques/portfolio/scaled-incumbent.md)

## Related leads

- [Combining Treasury futures carry with bond trend signals](combining-treasury-futures-carry-with-bond-trend-signals.md)
- [Extending bond carry to ultra-long Treasury contracts](extending-bond-carry-to-ultra-long-treasury-contracts.md)
