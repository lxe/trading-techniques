# Checking whether two market archives share the same upstream data

Two historical archives can agree exactly because both redistribute the same upstream snapshot. Identify what the second source can independently check before using a match as evidence for a simulated fill.

## Trace the origin of each field

For each distribution, record the stated original vendor, exchange coverage, observation or snapshot time, adjustment policy, transformation code and release version. Mark each link as documented, inferred or unknown. Keep delivery checksums to identify exact copies. Different compression or packaging can yield different checksums for identical underlying rows.

Select a comparison sample before examining agreement. For options, stratify by liquidity, expiration distance, moneyness and date. Match underlying, expiry, strike, right, multiplier and settlement convention before aligning times. Where one archive has only a daily label, classify the join as a contract-day comparison. It cannot resolve an intraday fill.

## Look for shared fingerprints

Compare each field separately, including quote sizes, open interest, volume, missing-value markers and unusual errors. Identical sparse fields or identical defects can suggest a common source. They do not establish one. Inspect rows present on only one side as well as matched rows.

One audit found exact agreement in all 254 selected contract-days across two distributions. Neither supplied the historical quote time needed to evaluate staleness. An independently retrieved underlying close could check the date and broad price scale while leaving the option spread untouched.

| Claim under review | More discriminating evidence |
|---|---|
| Contract identifiers were decoded correctly | Independently parsed contract terms and an official contract specification |
| A quoted spread existed by a decision | Timestamped observations for that contract and session with documented coverage |
| The order could trade its full quantity | Contemporaneous depth, order timing and defensible assumptions about queue and market impact |

A one-day exchange sample for other instruments can test a parser or book reconstruction. Limit the written conclusion to that operation. Keep uncertain source relationships attached to every downstream claim.

## Research value

1 + 3 + 1 + 1 — Perfect agreement between copies can create unwarranted confidence in an unverified market timestamp.

## Method reference

- [SPY preservation mirror](https://github.com/anahatsingh-ui/options-dataset-hist)
- [HistoricalData.net samples](https://historicaldata.net/samples.html)
- [Cboe interval quote data](https://datashop.cboe.com/option-quote-intervals)

## Project evidence

- [Exact option quotes from two public distributions](../../cases/corroboration-vendor-lineage.md)

## Related techniques

- [Counting independent studies across papers, repositories and forum threads](../corroboration/citation-families.md)
- [Auditing a historical feed against an overlapping reference month](../data/overlap-feed-audit.md)
- [Reconstructing a published trade table and testing its fill assumptions](../corroboration/trade-table-replay.md)
