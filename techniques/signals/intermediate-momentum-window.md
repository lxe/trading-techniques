# Momentum measured over the older half of the year

Intermediate momentum asks whether leadership from roughly seven to twelve months ago still predicts relative performance after the recent half-year is discarded. At the monthly decision, divide the adjusted price 127 sessions ago by the price 253 sessions ago and subtract one. Rank six style funds by this score. Assign half the gross budget to the two strongest and half to shorts in the two weakest. Within each side, allocate by inverse trailing volatility. Keep both the ranking and sizing clocks explicit because current volatility can change the position even when the older return is unchanged.

## A month-end calendar

For illustration, let T be the first trading session of the new month. Prepare orders after T−1 closes for execution at the T open. Use the same distribution-adjusted share basis at T−253 and T−127. Estimate volatility from the sixty daily simple returns through T−1. Require all six funds to have valid endpoints and positive sample volatility. Defer the rebalance otherwise. Use a stable identifier to break ties.

Normalize the inverse volatility scores separately within each side. Freeze quantities using the last known prices and record any difference from target weights after the opening fills. Hold until the next monthly rebalance.

## Different answers from different windows

Suppose a growth fund rises from 80 to 100 during the older interval and then drops to 90. Its intermediate score is +25%. Another fund rises from 80 to 88 and later reaches 110. It scores +10%, despite stronger recent performance. If both enter the long side with volatility estimates of 20% and 10%, respectively, their weights are approximately 16.67% and 33.33%. The highest score need not receive the most capital.

Dollar balance cannot guarantee beta balance across concentrated styles. Overlapping holdings can further reduce the effective distinction between the two sides. With fewer than four valid scores the selection procedure may even put one fund in both baskets.

Compare the older score with returns from T−127 to T−22 and T−253 to T−22. Use identical sizing and financing rules in all three tests. Also compare a long-only selection with equal investment across all eligible funds. Check each pair of baskets for overlap before submitting orders.

## Research value

0 + 1 + 0 + 1 — Changing the return window is easy once the decision cutoff is fixed.

## Method reference

- [Is momentum really momentum?](https://ideas.repec.org/a/eee/jfinec/v103y2012i3p429-453.html)

## Project evidence

- [Momentum measured over the older half of the year](../../cases/study-intermediate-momentum-window.md)

## Related techniques

- [Separating a signal from passive exposure](../design/matched-controls.md)
- [Inverse volatility weights with a position ceiling](../portfolio/capped-weights.md)
