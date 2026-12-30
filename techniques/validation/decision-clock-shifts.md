# Separating signal sampling times from execution latency

Identify whether a strategy depends on observing the market at a particular minute or on executing immediately after an observation. Freeze a reference schedule, execution model and input history. Assign each original checkpoint a stable ID so the same intended decision can be compared across runs.

## Run two independent branches

| Branch | At the original checkpoint t | At t + delay |
|---|---|---|
| Shift the decision | Suppress that scheduled evaluation | Rebuild the eligible feature window, evaluate the rule and size against current state. |
| Delay the order | Evaluate normally and queue the resulting intent | Release the original side, quantity and order parameters if still valid. Apply ordinary risk and buying-power checks. |

Use nonnegative delays for the order branch. Only the sampling branch can test earlier decisions. Preserve the reference cutoff, liquidation schedule and time-in-force policy. Declare what happens to orders still queued when a cancellation, protective exit or later signal arrives. Keep pending quantities visible to the sizing logic. Log expired or superseded intents instead of silently moving them to the next session.

The first fill must use a market event eligible after release under the simulator’s event-order convention. An observation that triggered the order cannot supply an earlier execution.

## Trace a threshold crossing

Suppose the rule buys above 101. Observations are 101.20 at 10:00, 100.80 at 10:05 and 102 at 10:15. Shifting the decision by five minutes removes the buy. Delaying the committed order by five minutes keeps the buy but exposes it to different quotes. The observed 100.80 is not a guaranteed fill price.

Require identical results at zero delay. For each offset, compare latest input, signal, intent, release, fill and cancellation by checkpoint. Separate missing signals from price changes on shared fills. Later decisions can diverge once account state changes. Count lost edge checkpoints on early closes and check whether the offset simply reproduces the next slot in a periodic grid.

## Research value

2 + 2 + 1 + 1 — Changing the sampling clock and delaying execution answer different questions.

## Method reference

- [Critiquing ten intraday strategy backtests, 2012–2026](https://www.reddit.com/r/algotrading/comments/1ytftrt/)
- [Long–short mean reversion in SPY since 2018](https://www.reddit.com/r/algotrading/comments/1ybvhu9/)

## Project evidence

- [Separating signal sampling times from execution latency](../../cases/study-decision-clock-shifts.md)

## Related techniques

- [Breakout bands by time of day](../signals/checkpoint-breakout.md)
- [Testing that later prices cannot change submitted orders](../simulation/fill-perturbation.md)
