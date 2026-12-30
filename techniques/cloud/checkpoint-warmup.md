# Rebuilding intraday checkpoint histories before the first decision

An intraday strategy can use the typical move by a particular time of day to set its entry band. A local mirror needs a separate history for each checkpoint. Twenty days of minute files do not guarantee twenty usable observations at 15:00.

## Rebuild the buffers before today's session

Fetch completed daily history for the previous close and daily risk estimates. Fetch enough prior minute history to populate the longest checkpoint window, extending the calendar range for holidays or missing sessions. Exclude the current session even if the feed has already returned today's bars.

For each instrument and earlier session, find the regular-session opening trade. For each scheduled checkpoint at or before that day's close, select the last eligible trade by that time. Require a positive opening price and a declared maximum age for the checkpoint observation. Append the absolute fractional change from open to checkpoint, retaining the newest twenty valid observations with their dates. Skip unavailable slots and record why.

## Match the estimator and its readiness rule

One design requires ten observations. For each available length among 10, 14 and 20, compute the mean of the latest values and give each resulting mean equal weight. At twelve observations only the ten-observation mean contributes. With means of 0.6%, 0.7% and 0.8%, the resulting band width is 0.7%.

For an open of 100 and previous close of 101, an upper band anchored to the larger price is `101 × 1.007 = 101.707`. Use the smaller price times `1 − 0.007` for the lower band. Keep today's observations outside the historical estimates until the next session.

Simulate a shortened session with a 13:00 close. The noon buffer may advance while the 15:00 buffer must remain unchanged. Compare a cold reconstruction with an incremental update by checkpoint date, sample count and estimator value. On a midday restart, restore today's positions and entry counters independently of the historical warmup.

## Research value

2 + 2 + 1 + 0 — A successful day count can hide stale or underpopulated histories at individual decision times.

## Project evidence

- [Historical same-clock movement buffers](../../cases/cloud-checkpoint-warmup.md)

## Related techniques

- [Keeping paginated history requests on one market feed](../cloud/feed-page-cursors.md)
- [Testing history queries at the decision clock](../data/history-boundary.md)
- [Rebuilding rolling indicators and pending risk state](../simulation/restart-state.md)
