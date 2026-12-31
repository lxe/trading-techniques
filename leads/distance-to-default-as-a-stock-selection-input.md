# Distance to default as a stock-selection input

**Lead W065**

An equity volatility shock may imply different solvency risk for two firms with different debt loads.

## Proposed rule

After a two-day filing lag, define debt D as short-term debt plus half of long-term debt. Let E be market capitalization and s annualized equity volatility. Estimate asset volatility v as (E × s + D × (0.05 + 0.25 × s)) divided by E + D. Rank by (log((E + D) divided by D) + trailing annual return − 0.5 × v²) divided by v. In the stock-selection arm buy the 30 firms with the largest distances and hedge their estimated market beta with index futures. In a separate market-wide test calculate the fraction of eligible nonfinancial S&P 500 firms with distance below two each month. Compare subsequent returns on high-yield credit, investment-grade credit, Treasuries and equities at different levels of this fraction. Fix the missing-firm rule in the denominator and report 2011–2014, 2015–2021 and 2022–2024 separately.

## Comparison

Specify the treatment of zero debt and missing reports. Compare ranks against simple leverage and volatility separately, then repeat within sectors.

## Evidence limitation

A related stock ranking approximated debt by total liabilities, floored at 1% of assets. It scored 0.04 Sharpe overall, with 0.50 in 2018–2021 and −0.55 in 2022–2024. The earlier comparison scored −0.29. The study used a different liability measure from short-term debt plus half of long-term debt and did not establish the performance of a market-wide distress trigger.

## Research value

2 + 2 + 1 + 0 — A broader liability measure changes the distance estimate, so it cannot settle the choice of debt proxy or the market-wide timing rule.

## Related techniques

- [Auditing the first observable filing](../techniques/data/filing-time.md)

## Related leads

- [Quarterly profitability and refinancing safety](quarterly-profitability-and-refinancing-safety.md)
- [Low leverage and cash generation with a market hedge](low-leverage-and-cash-generation-with-a-market-hedge.md)

## Sources

- [SEC EDGAR bulk company submissions archive](https://www.sec.gov/Archives/edgar/daily-index/bulkdata/submissions.zip)
- Forecasting Default with the Merton Distance to Default Model · `src-49495fbd3d7f`
- [Tracking systematic default risk](https://macrosynergy.com/research/tracking-systematic-macro-default-risk/)
- Distress risk and stock returns in the 2008 Campbell, Hilscher and Szilagyi study · `src-d995c427aa92`
