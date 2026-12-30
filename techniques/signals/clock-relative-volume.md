# Measuring breakout participation against the same clock interval

A participation filter compares the volume supporting a current breakout with ordinary volume at that point in the session. For each half-hour decision, sum only completed bars from the trailing thirty minutes. Divide by the median of the corresponding interval across fourteen preceding eligible sessions. Fix the volume definition, exchange calendar and reporting universe before estimating the threshold. Apply the result when opening a position. Keep exits available even if participation later falls.

## Which prints count

For an illustrative 10:30 New York decision, use trades stamped at or after 10:00 and strictly before 10:30 that arrived by the decision. With minute bars, the final eligible bar starts at 10:29 and ends at 10:30. If that bar arrives late, either wait and delay the order or mark the decision unavailable. Choose before testing. Exclude auction prints throughout this example and adjust historical share counts for any intervening splits.

Use only full intervals with confirmed feed coverage. Require fourteen historical counts and a strictly positive median. A verified empty current interval scores zero. An outage produces no score. With an illustrative threshold of one, allow a new entry if the ratio is at least one and the underlying breakout already qualifies. Send the order after both inputs are available.

## One trade under two data feeds

Suppose 10:00–10:30 normally trades 800,000 shares. Today it trades 920,000, giving a relative volume of 1.15. The identical count near the close against a 1.6 million median produces only 0.575. If a venue supplied 40% of prior volume but only 30% today, its own ratio would be 276,000 / 320,000 = 0.8625. The same market event could therefore pass one data definition and fail another.

A single venue’s share of activity can shift independently of total trading. Half days, halts, corrected prints and inclusion of opening auctions also affect the denominator. A low count caused by a feed interruption should be recorded as missing coverage. Treating it as low conviction can turn a data failure into a seemingly useful signal.

Log numerator, denominator, qualifying sessions and trade eligibility at each checkpoint. Build a transition table for decisions made on different volume definitions and inspect the trades that switch sides of the threshold. Compare the filter against randomly removing the same number of trades within each time bin to estimate how much of the apparent benefit comes from lower turnover alone.

## Research value

1 + 2 + 0 + 1 — Matching time of day avoids interpreting the normal volume curve as exceptional trading.

## Project evidence

- [Measuring breakout participation against the same clock interval](../../cases/study-clock-relative-volume.md)

## Related techniques

- [Breakout bands by time of day](../signals/checkpoint-breakout.md)
- [Testing history queries at the decision clock](../data/history-boundary.md)
