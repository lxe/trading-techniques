# Changes in annual report language across successive filings

**Lead W086**

Large changes in risk disclosures or management commentary may reveal information missed by comparing document sizes.

## Proposed rule

Retrieve consecutive annual reports for the same issuer and isolate risk factors and management discussion. Compute cosine or Jaccard similarity year over year within each section. Use the actual filing date and freeze the parser before ranking.

## Comparison

Compare section-level similarity with file-size change. Exclude truncated text and records missing issuer identity. Repeat in disjoint large- and mid-cap sets with the same cleaning and trade delay.

## Recorded result

A pilot matched 483 consecutive annual-report pairs for historical S&P 100 members over 2016–2024. Risk-factor text was available for 93.2% of pairs. Four full-text or section measures lost to their inversions. Risk-factor cosine similarity scored 0.339 Sharpe with 25 stocks, but four of seven years were negative. At 30 stocks it fell to 0.087 versus 0.107 for the inverse. The pilot does not establish performance for management discussion alone.

## Research value

2 + 2 + 1 + 1 — A five-stock change in the portfolio size erased the apparent advantage over the inverse ranking.

## Related techniques

- [Auditing the first observable filing](../techniques/data/filing-time.md)

## Related leads

- [Filing speed relative to the reporting period](filing-speed-relative-to-the-reporting-period.md)
- [Corporate event codes and filing amendments as stock exclusions](corporate-event-codes-and-filing-amendments-as-stock-exclusions.md)
- [Filing size changes and Friday evening disclosures](filing-size-changes-and-friday-evening-disclosures.md)

## Sources

- [SEC EDGAR bulk company submissions archive](https://www.sec.gov/Archives/edgar/daily-index/bulkdata/submissions.zip)
- [SEC EDGAR filing archive by company identifier](https://www.sec.gov/Archives/edgar/data)
- Lazy Prices · `src-165f709cf1e3`
- [Got Information? Investor Response to Form 10-K and Form 10-Q EDGAR Filings](https://www.sec.gov/rules/proposed/s70802/griffin1.htm)
- Financial filing readability and document size in the 2014 Loughran and McDonald study · `src-38e3953685df`
- [EDGAR filing corpus](https://huggingface.co/datasets/eloukas/edgar-corpus)
- [SEC annual filings since 2020](https://huggingface.co/datasets/juand-r/ai-sec-10k-filings-since-2020)
