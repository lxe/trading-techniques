# Sizing trends when fast and slow returns disagree

A fast and a slow return describe whether a recent move confirms a longer trend. Their signs can control a long-only asset’s share of its normal budget. A recent decline within a rising year can justify a different allocation from a rally within a falling year. Write down all four choices before measuring outcomes.

## Example state table

At each Friday close, or the last session of a shortened week, compare the latest adjusted close to those 252 and 21 sessions earlier. Classify strictly positive returns as rising and a zero or negative return as non-rising. For illustration, use these multipliers.

| Annual move | Monthly move | Fraction of normal budget |
|---|---|---:|
| Rising | Rising | 1.00 |
| Rising | Non-rising | 0.25 |
| Non-rising | Rising | 0.50 |
| Non-rising | Non-rising | 0.00 |

Apply the multiplier once to the asset’s preassigned budget. Trade at the following open and keep the remainder in the reserve. If the full history is missing, defer that rebalance and flag it separately from a deliberate exit.

## Testing the two disagreements

Consider a price of 110 against 100 a year ago and 115 a month ago. The second row applies. On a 20% budget the target is 5%, leaving 15% in reserve. A comparison rule that averages positive-return indicators over 21, 63, 126 and 252 sessions would invest 15% if three signs are positive. In both runs, give the reserve the same yield.

A faster response helps only if the signal persists beyond the next execution. Around a moving boundary the two-state disagreement may alternate every rebalance. The new controller can then sell after declines and buy back after rebounds, while the smoother baseline changes exposure gradually. Different average exposure can also masquerade as better timing.

Record a transition matrix with counts, holding durations and next-period returns. Match volatility targets and execution timing. Test the correction and rebound weights independently, then compare nearby fast windows. Check whether apparent gains persist when the largest regime transition is removed.

## Research value

0 + 1 + 0 + 1 — Explicit transition rules make trend changes reproducible without complex infrastructure.

## Project evidence

- [Sizing trends when fast and slow returns disagree](../../cases/study-fast-slow-states.md)

## Related techniques

- [Reducing trend size after repeated crossings](../signals/whipsaw-ramp.md)
- [Testing a neighborhood around a cutoff](../validation/threshold-neighborhood.md)
