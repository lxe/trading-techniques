# Filing speed relative to the reporting period

**Lead L247**

Companies that consistently report early may differ from firms needing longer to publish accounts.

## Proposed rule

Subtract calendar days from period end to actual filing from a fixed research benchmark of 60 days for annual reports and 40 for quarterly reports. Average four releases. Favor high scores at the next quarterly selection. The constants are modeling conventions.

## Comparison

Compare a single report with four. Rank within five dollar-volume groups to limit size effects and test release lags before any next-open fill.

## Recorded result

The four-report signal retained 0.59 Sharpe after liquidity grouping at doubled costs. Applying it to mid-cap stocks produced only 0.01 Sharpe. Early filing is observable only once the document arrives.

## Research value

2 + 2 + 1 + 1 — A simple reporting delay retained its effect after grouping by liquidity but failed to travel to a second universe.

Reproducibility 1/2 — The reported standalone results compare three cost levels for the same large-cap ranking. They do not verify the filing timestamps.

| Trading cost per side | Sharpe |
| --- | --- |
| 3 basis points | 0.59 |
| 6 basis points | 0.58 |
| 9 basis points | 0.57 |

## Related techniques

- [Auditing the first observable filing](../techniques/data/filing-time.md)

## Related leads

- [Repurchases and net share retirement in stock selection](repurchases-and-net-share-retirement-in-stock-selection.md)
- [Off-exchange short volume restricted to rising stock days](off-exchange-short-volume-restricted-to-rising-stock-days.md)
- [Short interest measured in days of trading volume](short-interest-measured-in-days-of-trading-volume.md)
- [Changes in annual report language across successive filings](changes-in-annual-report-language-across-successive-filings.md)
- [Corporate event codes and filing amendments as stock exclusions](corporate-event-codes-and-filing-amendments-as-stock-exclusions.md)

## Sources

- [SEC EDGAR bulk company submissions archive](https://www.sec.gov/Archives/edgar/daily-index/bulkdata/submissions.zip)
- [directEDGAR data dictionary for SEC filing dissemination times](https://directedgar.blog/support/updated-dissemination-time/)
- [SEC submissions history for Apple](https://data.sec.gov/submissions/CIK0000320193.json)
