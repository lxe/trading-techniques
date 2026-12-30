# Spot Bitcoin and ether with separate funding signals

**Lead L129B**

Crowding may differ across the two largest coins, favoring separate exposure adjustments.

## Proposed rule

Split risk equally between Bitcoin and ether with a 22% volatility target. For each, halve trend exposure when the last nine eight-hour funding prints average above 3.5 basis points and the 180-day 90th percentile. Raise by 30% for nonpositive funding above the 100-day price average. Cap total spot exposure at 100%.

## Comparison

Compare the same pair without funding adjustments and with one extra day of delay.

## Research value

1 + 1 + 0 + 0 — Equal-risk spot trades with a funding multiplier have different exposure from the Bitcoin-only comparison.

## Related leads

- [Perpetual funding as a spot crowding indicator](perpetual-funding-as-a-spot-crowding-indicator.md)
