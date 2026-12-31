# Short interest measured in days of trading volume

**Lead L248**

Crowded shorts may identify weak stocks even after adjusting short interest for the liquidity available to cover positions.

## Proposed rule

Rank low average days to cover over the last twelve published short-interest reports first. Days to cover divides shares sold short by typical daily share volume. Use the publication date of each report to establish eligibility.

## Comparison

Run the rank alone in each capitalization group. Compare shorting the opposite tail with a broad index hedge, and report each construction separately so a hedge change cannot masquerade as a time effect.

## Recorded result

The mid-cap long–short test with 50 names per side and 150 basis points of annual borrow returned 0.74 Sharpe. Separate index-hedged diagnostics were weak in 2025–2026. Small-cap Sharpe changed sign between years even though a two-signal blend stayed positive over both years combined.

The original proposal distinguished settled short inventory from gross daily short-sale volume. It also suggested ranking the negative change in outstanding short shares divided by average daily volume. That alternative measures new crowding rather than the total position outstanding. The results above refer to the level of days to cover.

## Research value

1 + 3 + 2 + 1 — The later standalone checks undermine a claim of stable performance based on the blended portfolio.

Reproducibility 1/2 — The two-year breakdown tests sign consistency within each index-hedged portfolio. Returns and risk scaling would be needed to calculate pooled Sharpe.

| Days-to-cover rank | 2025 Sharpe | 2026 Sharpe |
| --- | --- | --- |
| Mid-cap | 0.709 | −0.611 |
| Small-cap | 0.64 | −0.75 |

## Related techniques

- [Separate entry and retention ranks](../techniques/signals/rank-retention.md)

## Related leads

- [Repurchases and net share retirement in stock selection](repurchases-and-net-share-retirement-in-stock-selection.md)
- [Filing speed relative to the reporting period](filing-speed-relative-to-the-reporting-period.md)
- [Failed deliveries as an alternative to short-interest crowding](failed-deliveries-as-an-alternative-to-short-interest-crowding.md)
- [Off-exchange short volume restricted to rising stock days](off-exchange-short-volume-restricted-to-rising-stock-days.md)
- [Quarterly timing risk in a hedged mid-cap stock portfolio](quarterly-timing-risk-in-a-hedged-mid-cap-stock-portfolio.md)

## Sources

- [FINRA short interest for 13 January 2017](https://cdn.finra.org/equity/otcmarket/biweekly/shrt20170113.csv)
- [FINRA short interest for 13 December 2024](https://cdn.finra.org/equity/otcmarket/biweekly/shrt20241213.csv)
- [FINRA equity short interest API](https://api.finra.org/data/group/otcMarket/name/equityShortInterest)
