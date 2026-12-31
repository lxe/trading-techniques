# Short-interest rankings at the first public release

**Lead C06**

A short-interest report describes positions on its settlement date. A rebalance between settlement and publication cannot know those positions even if a nearby date shift happens to leave every trade unchanged.

## Proposed rule

For each reporting date attach the first publication timestamp and allow only reports released before the order decision. Compare this with a conservative fallback that waits thirteen calendar days after settlement. Check the date actually read by the selection process when a saved snapshot is reloaded.

## Comparison

Repeat the same quarterly ranking with eleven-, twelve-, thirteen- and fourteen-day delays. Log which reports cross the decision boundary. Equal performance under nearby delays cannot verify availability between rebalances, so also inspect individual release dates.

## Recorded result

The eleven-, twelve- and thirteen-day runs matched exactly in the recorded comparison through 2024. The fourteen-day variant differed slightly. The research implementation adopted the longer thirteen-day fallback while keeping a consistent snapshot date field.

## Research value

2 + 3 + 2 + 1 — A report can arrive after an assumed date without changing a quarterly portfolio. Testing a particular release clock and testing return sensitivity answer different questions.

Reproducibility 1/2 — These are the reported matched delay comparisons. They demonstrate sensitivity to the boundary but cannot reconstruct the publication calendar.

| Calendar-day delay | Annual growth | Sharpe |
| --- | --- | --- |
| 11 | 7.72% | 0.974 |
| 12 | 7.72% | 0.974 |
| 13 | 7.72% | 0.974 |
| 14 | 7.77% | 0.984 |

## Related techniques

- [Auditing the first observable filing](../techniques/data/filing-time.md)
- [Testing history queries at the decision clock](../techniques/data/history-boundary.md)

## Related leads

- [Short interest measured in days of trading volume](short-interest-measured-in-days-of-trading-volume.md)
- [Off-exchange short volume restricted to rising stock days](off-exchange-short-volume-restricted-to-rising-stock-days.md)

## Sources

- [Days to Cover and Stock Returns](https://ideas.repec.org/p/nbr/nberwo/21166.html)
- [FINRA short interest reporting and publication schedule](https://www.finra.org/filing-reporting/regulatory-filing-systems/short-interest)
- [FINRA equity short interest API](https://api.finra.org/data/group/otcMarket/name/equityShortInterest)
