# Measuring how a published effect changes before the first possible fill

A published event return may begin before the strategy can observe the event or enter the market. Measure the portion that would be missed at the first executable fill before treating a paper as support for a trading rule.

## Map the study to observable events

Extract the original instrument, sample, event timestamp, return endpoints, price convention and control from the paper. Record which fields came only from an abstract. Put the proposed implementation beside them. An unspecified original timestamp stays unresolved even if a later implementation uses a precise one.

For an auction study, separate the date announcement, auction, publication of results, receipt of those results and settlement. A scheduled position might require only the announcement. A rule conditional on auction-day closing prices must wait for the close. Check each event against an independent official calendar and retain reschedules, exclusions and overlapping windows.

## Account for the interval lost before entry

Where the original study and the trade share an endpoint and price basis, decompose the gross return.

```text
1 + study return = (entry price / study start price) × (end price / entry price)
```

For example, a price of 100 at the study start, 101 at the first eligible entry and 100.80 at the endpoint gives a study return of +0.8%. The later trade loses about 0.198% before costs. If only daily closes exist, leave the intraday decomposition unmeasured. A yield change also needs a separate conversion before comparison with a price return.

## Challenge the implementation

Freeze one event list. Compare the trade with passive exposure and a displaced calendar, counting overlaps and turnover again after displacement. Repeat using an alternative instrument with comparable maturity and a separately constructed total-return series. Record duration, financing and roll differences.

In one next-open Treasury test, both the futures and fund versions lost on the actual calendar while a ten-session shift produced positive excess Sharpe. That result undermines the later-entry trade. The unobserved auction-day move remains a separate empirical question.

## Research value

2 + 2 + 1 + 1 — A paper can measure a response that ends before the strategy obtains the data needed to enter.

## Method reference

- [Treasury auction research](https://academic.oup.com/rfs/article-abstract/26/8/1891/1589893)
- [New York Fed inventory study](https://www.newyorkfed.org/research/staff_reports/sr1188)
- [Treasury auction records](https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/auctions_query)

## Project evidence

- [Auction research translated into next-open trades](../../cases/corroboration-paper-trade-gaps.md)

## Related techniques

- [Testing Treasury returns after an auction clears](../signals/post-auction-relief.md)
- [Counting independent studies across papers, repositories and forum threads](../corroboration/citation-families.md)
- [Separating signal sampling times from execution latency](../validation/decision-clock-shifts.md)
