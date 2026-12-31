# Distance to default as a stock-selection input

**Lead W065**

An equity volatility shock may imply different solvency risk for two firms with different debt loads.

## Proposed rule

After a two-day filing lag, define debt D as short-term debt plus half of long-term debt. Let E be market capitalization and s annualized equity volatility. Estimate asset volatility v as (E × s + D × (0.05 + 0.25 × s)) divided by E + D. Rank by (log((E + D) divided by D) + trailing annual return − 0.5 × v²) divided by v.

## Comparison

Specify the treatment of zero debt and missing reports. Compare ranks against simple leverage and volatility separately, then repeat within sectors.

## Evidence limitation

No independent result for the stated structural score was available.

## Research value

2 + 2 + 1 + 0 — An explicit debt proxy makes the incremental value over standalone volatility testable.

## Related techniques

- [Auditing the first observable filing](../techniques/data/filing-time.md)

## Related leads

- [Quarterly profitability and refinancing safety](quarterly-profitability-and-refinancing-safety.md)
- [Low leverage and cash generation with a market hedge](low-leverage-and-cash-generation-with-a-market-hedge.md)

## Sources

- [SEC EDGAR bulk company submissions archive](https://www.sec.gov/Archives/edgar/daily-index/bulkdata/submissions.zip)
- Forecasting Default with the Merton Distance to Default Model · `src-49495fbd3d7f`
- [Tracking systematic default risk](https://macrosynergy.com/research/tracking-systematic-macro-default-risk/)
