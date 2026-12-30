# Testing Treasury returns after an auction clears

The post-auction relief hypothesis predicts that temporary price pressure ahead of a Treasury sale unwinds when the auction clears. Use the announced auction calendar for nominal ten-year notes and thirty-year bonds. Keep announcement, auction and settlement timestamps distinct. Match each auction to a tradable instrument of similar maturity.

## A three-interval test

Label the actual auction session zero. As an illustrative rule, go long one unit at the open of session +1 and exit at the open of session +4. This captures three open-to-open returns. A conditional version also requires the selected instrument to have declined between the close of session −3 and the close of session zero. Use comparable prices on both dates. A reopening is a new event only if that treatment was specified before the test.

An auction on Wednesday with no intervening holiday produces a Thursday open entry and Tuesday open exit. If the note traded at 111.50 three sessions before the auction and closed Wednesday at 111.00, the conditional version qualifies too. A second auction on Thursday creates overlapping windows. For example, reserve separate budgets for ten- and thirty-year events and ignore overlapping entries within each maturity until the current position has closed.

## Interpreting the event clock

Overlapping auctions can turn one issuance week into several correlated observations. A position based on the auction-day close cannot capture an earlier rebound that same afternoon. A decline measured through the close can include the auction response itself. Label this as a close-based condition when comparing it with studies using intraday concessions.

Audit dates against the original release calendar. Compare passive duration exposure, a seven-session event shift and the opposite trade. Report separate ten- and thirty-year contributions, handling holiday and reopening dates explicitly. Retest with total-return bond funds to check dependence on contract stitching.

## Research value

1 + 1 + 1 + 1 — A clean event window separates pre-auction pressure from relief after the release.

## Method reference

- [Anticipated and Repeated Shocks in Liquid Markets](https://doi.org/10.1093/rfs/hht034)
- [Treasury auction inventory · NY Fed staff report 1188](https://www.newyorkfed.org/research/staff_reports/sr1188)
- [api.fiscaldata.treasury.gov · auctions query](https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/auctions_query)

## Project evidence

- [Testing Treasury returns after an auction clears](../../cases/study-post-auction-relief.md)

## Related techniques

- [Defining event windows in exchange sessions](../signals/session-calendar.md)
- [Separating a signal from passive exposure](../design/matched-controls.md)
