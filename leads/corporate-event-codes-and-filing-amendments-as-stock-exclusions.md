# Corporate event codes and filing amendments as stock exclusions

**Lead W096**

A reporting correction or impairment can carry more information than the total number of current reports a company files.

## Proposed rule

From public acceptance times count Form 8-K filings in the prior six or twelve months containing items 2.05, 2.06, 4.01, 4.02 or 5.02. Count a filing once even if several codes match. Separately count amendments to annual, quarterly and current reports. Exclude flagged names from the top 30 stocks and refill from ranks 31 through 40 under a fixed fallback rule.

## Comparison

Compare with total filing frequency, exclusions based on items 1.01, 7.01 or 2.02, and the reversed screen. Inspect item 5.02 separately because a management disclosure need not indicate distress.

## Recorded result

In a portfolio of historical S&P 500 constituents, all six exclusions fell short of the unfiltered 0.974 Sharpe. Excluding severe current-report events over 180 or 365 days produced 0.889 or 0.928. The annual amendment filter scored 0.923. A separate S&P 100 test flagged 16% of stocks under the combined annual rule and reduced double-cost Sharpe by 0.027–0.034 across four configurations.

## Research value

2 + 3 + 2 + 1 — Excluding severe filing events also removed positions that helped the original ranking. The comparison includes both membership and performance effects.

## Related techniques

- [Auditing the first observable filing](../techniques/data/filing-time.md)

## Related leads

- [Filing speed relative to the reporting period](filing-speed-relative-to-the-reporting-period.md)
- [Changes in annual report language across successive filings](changes-in-annual-report-language-across-successive-filings.md)
- [Shelf registrations and potential share issuance after buybacks](shelf-registrations-and-potential-share-issuance-after-buybacks.md)

## Sources

- [SEC filing history for IBM, including Form 8-K item codes and shelf registrations](https://data.sec.gov/submissions/CIK0000051143.json)
- [SEC EDGAR bulk company submissions archive](https://www.sec.gov/Archives/edgar/daily-index/bulkdata/submissions.zip)
- [SEC Financial Reporting Manual, Topic 1, registrants’ financial statements](https://www.sec.gov/about/divisions-offices/division-corporation-finance/financial-reporting-manual/frm-topic-1)
- Corporate event reporting in the 2022 Ben-Rephael and coauthors study · `src-6338c4694e5c`
- Form 8-K disclosures in the 2010 Lerman and Livnat study · `src-7e88f05c16b1`
