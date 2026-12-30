# Reducing trend size after repeated crossings

A whipsaw filter reduces trend exposure after repeated crossings of a moving average. The idea is that a market repeatedly switching direction may make the underlying trend rule expensive to follow. Measure whether the proposed reductions actually change executed exposure.

## Counting crossings

For example, after each session compare its adjusted close with the arithmetic mean of the latest fifty closes including that session. Record +1 above and −1 below. If they are equal carry forward the most recent nonzero sign. At initialization wait for the first nonzero sign.

Use the most recent sixty transitions, requiring sixty-one signs for a full window. Count adjacent pairs that differ. With a shorter history, one possible warmup policy waits for thirty transitions and then uses the following estimate.

    normalized count = observed crossings × 60 / observed transitions
    multiplier = max(0.50, 1 − 0.125 × max(0, normalized count − 4))

Apply the multiplier to the signed trend target at the next scheduled rebalance. Estimate the new quantity from prices available at submission and process reductions before any turnover tolerance. Track both the requested target and the actual filled quantity.

## Two checks for the counter

A sequence of signs +, −, −, +, −, +, +, − contains five changes across seven transitions. Inserting an equality between the two negatives should leave five changes. Treating zero as a separate sign could add two fictitious crossings. This short sequence tests counting alone and is too short to trade under the illustrative warmup rule.

In a full sixty-transition window with five changes the multiplier is 0.875. A base weight of 32% becomes 28%. A five-percentage-point trading tolerance could suppress the four-point cut unless the order layer gives risk reductions priority. With five changes in only thirty transitions the normalized count is ten, placing the multiplier at its 0.50 floor.

Replay three through nine crossings and compare against both the unfiltered trend and a binary reduction at seven. Report trades, turnover and realized exposure around the thresholds.

## Research value

1 + 2 + 1 + 1 — A graded response can reduce turnover around a discontinuous threshold.

## Project evidence

- [Trend whipsaw and inactive allocations](../../cases/trend.md)
- [Intraday bands and lagged volatility threshold](../../cases/breakout.md)

## Related techniques

- [Testing a neighborhood around a cutoff](../validation/threshold-neighborhood.md)
- [Giving protective reductions priority over turnover rules](../execution/risk-cuts.md)
- [Sizing trends when fast and slow returns disagree](../signals/fast-slow-states.md)
