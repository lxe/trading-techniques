# Bitcoin returns inside and outside US fund trading hours

**Lead W037**

A bitcoin trend visible in daily data may earn most of its return while a US-listed fund cannot trade. Timing the split determines how much of that return a fund holder could capture.

## Proposed rule

Partition each fund trading cycle into 09:35 to 15:55 Eastern and 15:55 to 09:35 on the next trading day. Use the exchange calendar for holidays and shorter sessions. Measure both legs on the continuous underlying and, where observed, on executable fund prices.

## Comparison

Separate the 2017–2024 proxy history from actual 2024 fund quotes. Compare holding both legs with trading each one separately after spreads. Isolate weekends so a three-day gap does not receive the same interpretation as an ordinary overnight interval.

## Evidence limitation

The proposal specifies session boundaries. It provides no measured session split for actual fund prices. A separate breakout test does not answer this attribution question.

## Research value

2 + 2 + 1 + 0 — A clear split between proxy history and real trading hours prevents attributing an overnight move to a position initiated after the opening gap.

## Related techniques

- [Testing history queries at the decision clock](../techniques/data/history-boundary.md)

## Related leads

- [Bitcoin weekend direction and Monday returns](bitcoin-weekend-direction-and-monday-returns.md)
- [Bitcoin breakouts during US equity hours](bitcoin-breakouts-during-us-equity-hours.md)
- [Weekend Bitcoin returns as a Monday equity signal](weekend-bitcoin-returns-as-a-monday-equity-signal.md)
