# Reconstructing a published trade table and testing its fill assumptions

A trade table may show starting equity, an entry price, an exit price and ending equity without identifying how many contracts changed hands. Reconstruct the implied quantity and compare it with independent market observations. This tests whether the table balances and whether its assumed fills have support.

## Recover quantities without using later balances for sizing

For a fully paid long option, let the premium be quoted per underlying share, the multiplier be shares per contract and fees be dollars per contract. For this illustrative model, assume the trade opens and closes in full with no other cash flows.

```text
unit_cost = entry_ask × multiplier + entry_fee
contracts = floor(available_premium_budget / unit_cost)
net_per_contract = (exit_bid − entry_ask) × multiplier − entry_fee − exit_fee
ending_equity = starting_equity + contracts × net_per_contract
```

Independently divide the reported equity change by net profit per contract. A noninteger implied quantity may indicate rounded display prices, omitted costs or other positions. Bound the answer using the reported precision and leave zero-profit rows indeterminate. Keep the source's original dates, including losses and rows without an exit. Selected winners can check arithmetic only.

## Check the price and size of each leg

Match the contract and the first quote observable after each eligible order time. Compare the same transitions at midpoint, crossing the spread and crossing with fees. Flag absent quotes and sizes smaller than the required quantity. Without timestamps, restrict the result to an arithmetic sensitivity test.

For example, a $1,000 budget and $1.00 ask with a multiplier of 100 buy ten contracts before fees. A $0.65 opening fee per contract reduces that to nine. If the ask displays only three contracts, the remaining six require a separate fill assumption. Rerun subsequent budgets using actual simulated proceeds and any unsettled cash constraints.

A one-day study of 279 related quote pairs saw the positive fraction fall from 37.28% at midpoint to 13.26% after crossing and fees. Shared quotes make those pairs dependent. The comparison diagnoses price sensitivity without estimating a long-run win rate.

## Research value

2 + 3 + 1 + 1 — Independently recovering quantities exposes infeasible compounding even when a published table balances.

## Method reference

- [Cboe interval quote sample description](https://datashop.cboe.com/option-quote-intervals)

## Project evidence

- [Independent reconstruction of option price transitions](../../cases/corroboration-trade-table-replay.md)

## Related techniques

- [Checking whether two market archives share the same upstream data](../corroboration/vendor-lineage.md)
- [Selecting a fill reference for normal, locked and missing quotes](../execution/quote-side-reference.md)
- [Preventing duplicate orders during delayed callbacks](../execution/partial-fills.md)
- [Testing account size with discrete positions](../portfolio/scale-ladder.md)
