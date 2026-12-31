# Simplifying defensive allocation rules

**Lead L213**

Using the same checks across portfolio components might reduce complexity at a cost to crisis protection.

## Proposed rule

Change one rule at a time. Condition dip buying on accelerating correlation, split defensive funds equally between gold and Treasuries, or require two gold trend filters.

## Comparison

Test each variant during 2008–2014 and separately with 2020 removed. Keep the original funding priority fixed.

## Recorded result

None of the three changes survived. The correlation rule weakened crisis performance, and the two allocation changes reduced Sharpe in multiple windows.

## Research value

0 + 1 + 1 + 1 — The three-rule summary identifies separate failures without isolating their magnitudes in this record.

## Related leads

- [Shared gold trend rules across allocations](shared-gold-trend-rules-across-allocations.md)
- [Combining a weak close with rising correlation](combining-a-weak-close-with-rising-correlation.md)
- [Gold and Treasury fallback priority](gold-and-treasury-fallback-priority.md)
- [Two moving averages for defensive gold](two-moving-averages-for-defensive-gold.md)
