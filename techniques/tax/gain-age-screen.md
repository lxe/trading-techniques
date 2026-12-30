# Measuring gains close enough to a holding-period threshold

Before testing a delayed-sale rule, measure how much gain could plausibly change classification under the model. A large total gain says little about that opportunity if nearly all positions close far from the threshold.

## Estimate an opportunity bound

Replay the original strategy first. For each profitable closing lot, store its gain, modeled age, earliest eligible sale date under the alternative classification and the latest permitted delay. Keep the original ranking, exit reason and risk state. Exclude forced exits and any holding whose classification cannot change during the allowed extension.

For a first estimate, hold prices constant and multiply the sum of eligible gains by the assumed difference in charge rates. Suppose 800 profitable lots earned $250,000 in aggregate. Only six lots with $3,000 of gains can cross the boundary within thirty days. At a hypothetical ten-percentage-point rate difference the gross gain from changing their classification is at most $300 under these assumptions. Counting total gains would suggest $25,000.

The bound concerns a fixed set of original sales at constant prices. It does not bound gains or losses created by changing the trading rule.

## Distinguish age from ordinary retention

Run three alternatives against the unchanged baseline. Extend holdings near the classification threshold, extend an equal number of similar winners far from it, and loosen the ordinary rank-based exit without using age. Keep the same risk exits in each version.

Measure eligible gains, gains that actually crossed the threshold, turnover, replacement trades missed and terminal wealth. Repeat under identical charge rates for both age groups. An improvement that survives equal rates may come from retaining winners longer. Report that effect separately from any change in classification.

## Research value

2 + 3 + 1 + 1 — The distribution of gain dollars by lot age can rule out a proposed deferral strategy before an expensive parameter search.

## Project evidence

- [How much stock profit could change age category](../../cases/study-gain-age-screen.md)

## Related techniques

- [Replaying tax lot selection across accounting periods](../tax/lot-replay.md)
- [Separate entry and retention ranks](../signals/rank-retention.md)
- [Counting decisions a rule actually changes](../design/intervention-counts.md)
