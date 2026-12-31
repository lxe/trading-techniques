# Two return horizons for defensive gold and Treasury holdings

**Lead W110**

A single return threshold can switch a defensive allocation entirely on or off as one old price leaves the window. Two horizons allow partial exposure when the signals disagree.

## Proposed rule

For GLD and IEF calculate returns over 50 and 125 completed sessions. Give each positive return half a vote. Multiply each fund’s eligible defensive weight by its vote total, retaining cash for any unfilled amount. Compare against the prior single return condition near 64 sessions.

## Comparison

Test the two funds together and then gold alone. Separately allow unused allocation to pass to the next eligible asset. Keep the funding order and risk cap explicit so a new signal is distinguishable from a larger position.

## Recorded result

Across the four portfolio models the full variants reduced development Sharpe by 0.015 to 0.056 at double costs and annual growth by 0.21 to 0.80 percentage points. Earlier stress Sharpe fell by 0.041 to 0.093. Applying the change only to gold was also negative after excluding 2020.

## Research value

1 + 2 + 1 + 1 — A smoother eligibility rule offered a smaller step between positions but did not improve results across these periods.

## Related techniques

- [Defensive allocation by stock–bond correlation and yield changes](../techniques/portfolio/defensive-asset-routing.md)

## Related leads

- [Three defensive funds selected by 64-session returns](three-defensive-funds-selected-by-64-session-returns.md)
- [Shared gold trend rules across allocations](shared-gold-trend-rules-across-allocations.md)

## Sources

- [Quantpedia 2026 quantitative research reading list](https://quantpedia.com/top-ten-blog-posts-on-quantpedia-in-2026/)
- Active Dual Momentum GTAA Strategy · `src-ce0faad42c77`
