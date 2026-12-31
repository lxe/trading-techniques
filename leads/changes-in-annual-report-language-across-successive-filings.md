# Changes in annual report language across successive filings

**Lead W086**

Large changes in risk disclosures or management commentary may reveal information missed by comparing document sizes.

## Proposed rule

Retrieve consecutive annual reports for the same issuer and isolate risk factors and management discussion. Compute cosine or Jaccard similarity year over year within each section. Use the actual filing date and freeze the parser before ranking.

## Comparison

Compare section-level similarity with file-size change. Exclude truncated text and records missing issuer identity. Repeat in disjoint large- and mid-cap sets with the same cleaning and trade delay.

## Evidence limitation

The initial review rejected datasets containing unkeyed chunks or truncated sections. It did not establish portfolio returns for complete filings.

## Research value

2 + 2 + 1 + 0 — The section and identity checks prevent changes in document packaging from masquerading as changes in disclosure.

## Related techniques

- [Auditing the first observable filing](../techniques/data/filing-time.md)

## Related leads

- [Filing speed relative to the reporting period](filing-speed-relative-to-the-reporting-period.md)
- [Corporate event codes and filing amendments as stock exclusions](corporate-event-codes-and-filing-amendments-as-stock-exclusions.md)

## Sources

- [SEC EDGAR bulk company submissions archive](https://www.sec.gov/Archives/edgar/daily-index/bulkdata/submissions.zip)
- [SEC EDGAR filing archive by company identifier](https://www.sec.gov/Archives/edgar/data)
