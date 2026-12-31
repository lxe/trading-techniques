# Repurchases and net share retirement in stock selection

**Lead L236**

Reported repurchases can coexist with dilution from new issuance. Combining expenditure with actual share retirement may better measure capital returned to shareholders.

## Proposed rule

Rank repurchase spending relative to assets and the negative year-over-year change in split-adjusted shares outstanding. Average percentile ranks equally. Lag filed statements by two sessions and trade quarterly at the following open using historical index membership.

## Comparison

Test each component separately. Hold the score fixed in a disjoint mid-cap universe and apply the same liquidity floor to both legs. Compare against reversing the ranks.

## Recorded result

The mid-cap test with 50 names per side and 150 basis points of annual borrow reported 6.19% annual growth and 0.50 Sharpe. Six of seven years were positive. A later two-factor version also changed the hedge and holding count.

## Research value

2 + 2 + 1 + 1 — The split-adjusted share count checks whether a cash outflow actually reduced outstanding equity.

## Related techniques

- [Auditing the first observable filing](../techniques/data/filing-time.md)

## Related leads

- [Off-exchange short volume restricted to rising stock days](off-exchange-short-volume-restricted-to-rising-stock-days.md)
- [Filing speed relative to the reporting period](filing-speed-relative-to-the-reporting-period.md)
- [Short interest measured in days of trading volume](short-interest-measured-in-days-of-trading-volume.md)
- [Net payout yield within sectors](net-payout-yield-within-sectors.md)
- [Shelf registrations and potential share issuance after buybacks](shelf-registrations-and-potential-share-issuance-after-buybacks.md)
- [Cash dividends in a stock ranking based on share retirement](cash-dividends-in-a-stock-ranking-based-on-share-retirement.md)

## Sources

- [SEC XBRL company facts for Apple](https://data.sec.gov/api/xbrl/companyfacts/CIK0000320193.json)
- [On the Importance of Measuring Payout Yield: Implications for Empirical Asset Pricing](https://ideas.repec.org/a/bla/jfinan/v62y2007i2p877-915.html)
- Share issuance and subsequent equity returns in the 2008 Pontiff and Woodgate study · `src-5853353cc686`
