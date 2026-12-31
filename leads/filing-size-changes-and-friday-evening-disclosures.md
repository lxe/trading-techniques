# Filing size changes and Friday evening disclosures

**Lead W043**

Annual report growth may reflect changing content or simply a change in filing format. An unusual share of late-Friday filings may likewise reflect a company’s reporting routine.

## Proposed rule

For each issuer compare annual and quarterly report byte counts with the same fiscal period one year earlier. Rank negative log growth within groups that use the same inline reporting format. Separately calculate the fraction of annual, quarterly and current reports accepted on Fridays at or after 16:00 Eastern over four quarters.

## Comparison

Compare with a simple count of current reports and a count of amendments. Use acceptance time for availability. Strip document-format changes before interpreting a larger file as a substantive disclosure change. Check whether late-Friday reporting adds anything to ordinary filing speed.

## Recorded result

Ten metadata signals were rejected in a study of 277,510 filings over 2008–2024. Penalizing growth in annual report size and penalizing Friday evening reporting both produced negative Sharpe. The summary does not establish that the full same-format control was used in each comparison.

## Research value

2 + 2 + 2 + 1 — File size and timing are cheap proxies for disclosure changes. Their recorded failure sets a baseline for studies that parse the actual text or isolate event types.

Reproducibility 1/2 — Reported Sharpe ratios for selected metadata rankings. These are individual comparisons, not contributions to a combined signal.

| Input penalized | Sharpe |
| --- | --- |
| Annual file growth | −0.36 |
| Friday after close | −0.38 |
| Amendments | −0.17 |
| Current report count | 0.03 |

## Related techniques

- [Auditing the first observable filing](../techniques/data/filing-time.md)

## Related leads

- [Filing speed relative to the reporting period](filing-speed-relative-to-the-reporting-period.md)
- [Changes in annual report language across successive filings](changes-in-annual-report-language-across-successive-filings.md)
- [Corporate event codes and filing amendments as stock exclusions](corporate-event-codes-and-filing-amendments-as-stock-exclusions.md)

## Sources

- Lazy Prices · `src-165f709cf1e3`
- Strategic timing of earnings news in the 2015 deHaan, Shevlin and Thornock study · `src-1df3179253c0`
- [Got Information? Investor Response to Form 10-K and Form 10-Q EDGAR Filings](https://www.sec.gov/rules/proposed/s70802/griffin1.htm)
- [SEC EDGAR bulk company submissions archive](https://www.sec.gov/Archives/edgar/daily-index/bulkdata/submissions.zip)
- Financial filing readability and document size in the 2014 Loughran and McDonald study · `src-38e3953685df`
- Friday earnings announcements and investor attention in the 2009 DellaVigna and Pollet study · `src-b71e1ebb2063`
