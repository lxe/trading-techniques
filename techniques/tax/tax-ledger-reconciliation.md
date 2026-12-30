# Reconciling annual gains with instrument-level tax records

A reporting table should be reproducible from the same events as the tax calculation. Write a recognition record for every disposed lot and eligible year-end mark. Include its source event, lot, accounting year, instrument, reporting group, recognition category and signed amount. Give a deferred loss its own link to replacement inventory.

Aggregate independently by year and by instrument group. For each recognition category, sum the years and compare with the sum across groups. Also reconcile by year and group when both dimensions are available. Keep the contract category intact until these checks pass. A later split between short- and long-term rates belongs to the tax calculation.

## A matching total can conceal a classification error

In a synthetic ledger one contract earns $1,000 and a later fund position earns $1,500. Both represent the same underlying. A report assigning half the combined $2,500 to each category balances overall, yet overstates the contract result by $250. Require $1,000 in the contract column and $1,500 in the fund’s short-term column in both views.

Separately verify that every adjustment reserved for a future opening fill was consumed exactly once. At the end of a complete replay the unmatched reservation balance should be zero. Adjusted basis still carried by an open lot is valid inventory. For a history ending inside the matching window, report unresolved losses separately.

Calculate differences before display rounding. Test a swapped category, an omitted journal entry and a duplicated replacement reservation independently. Rebuild the report from the journal and compare it with the serialized chart inputs to catch changes introduced only at presentation.

## Research value

1 + 2 + 1 + 1 — Separate category totals catch offsetting allocation errors that leave overall income unchanged.

## Project evidence

- [Checking mixed contract and fund gains by category](../../cases/study-tax-ledger-reconciliation.md)

## Related techniques

- [Preventing reuse of replacement units across loss matches](../tax/replacement-capacity.md)
- [Testing portfolio conservation independently of the execution engine](../simulation/ledger-conservation.md)
