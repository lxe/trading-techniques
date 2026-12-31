# Short-exempt trading activity across reporting eras

**Lead S5384**

Exempt short sales might contain information distinct from total short-sale activity, but that relationship may shift with the reporting period.

## Proposed rule

Reconcile the sum of the two daily reporting facilities against consolidated counts before extending the sample. Rank historical constituents by their 20-session short-exempt ratio. Test its level and its ratio to the 252-session level separately from a market aggregate. Freeze the volume denominator before replication.

## Comparison

Hold market beta near zero in the cross-sectional test. Keep 2011–2014 and 2015–2018 separate from the original 2019–2024 screen. Compare the market trigger against its inverse.

## Recorded result

The apparent signal broke down when the earlier records were added. The aggregate signal also changed from a 0.049 portfolio Sharpe gain at double costs to losses of 0.041 to 0.132 during 2015–2018.

## Research value

2 + 3 + 2 + 1 — Reconstructing earlier reporting coverage reversed both a stock-ranking result and a market filter.

Reproducibility 1/2 — The reported stock-spread Sharpe ratios allow a period comparison. The level and dynamic signals use different transformations and the underlying counts are unavailable.

| Window | 20-session level | Relative to 252 sessions |
| --- | --- | --- |
| 2011–2014 | Unreported | −0.72 |
| 2015–2018 | −0.88 | −0.02 |
| 2019–2024 | 0.55 | Unreported |

## Related techniques

- [Resolving overlapping market feeds with explicit precedence](../techniques/data/feed-precedence.md)

## Related leads

- [Off-exchange volume share with split-consistent denominators](off-exchange-volume-share-with-split-consistent-denominators.md)
- [Abnormal off-exchange short-sale activity](abnormal-off-exchange-short-sale-activity.md)
- [Off-exchange short volume restricted to rising stock days](off-exchange-short-volume-restricted-to-rising-stock-days.md)

## Sources

- [FINRA information notice on short sale volume data, May 10, 2019](https://www.finra.org/rules-guidance/notices/information-notice-051019)
- [FINRA short sale volume data catalog](https://www.finra.org/finra-data/browse-catalog/short-sale-volume-data)
