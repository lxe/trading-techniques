# Isolating the value of liquid reserves

Compare keeping spendable cash with investing the same reserve in a short-duration fund. Use identical signals in both accounts. Maintain separate balances for settled cash, unsettled proceeds and cash committed to other orders. A sale changes buying power only when the account model permits reuse.

## A sale that falls short

An account holds 30,000 in the fund and 5,000 available cash. An entry requires 20,000 including its own costs. Selling 15,000 of the fund at a fee of three basis points nets 14,995.50, leaving the entry short by 4.50. If immediate reuse is permitted, sell at least 15,000 / 0.9997, rounded up to the next tradable lot. If the account requires settlement first, even a larger sale may not fund this entry.

Compare with holding 20,000 in cash throughout. If the fund earns one percentage point more than cash for 30 days, the extra cash forgoes about 12.33 on a simple 365-day basis. Two avoided round trips at roughly nine each could exceed that cost. Measure filled quantity separately because a skipped trade changes the comparison again.

Repeat with zero yield, a less favorable interest rate and inverted entries. Report reserve transactions, eligible signals, filled quantity and minimum available cash. Check whether changing the reserve affects unrelated account modes.

## Research value

2 + 2 + 1 + 1 — Reserve yield, transaction costs and purchasing power affect different parts of the replay.

## Project evidence

- [Funding intraday trades with idle cash](../../cases/sweep.md)
- [Execution switches that rarely bind](../../cases/sparse.md)

## Related techniques

- [Computing funding trims on planned positions](../execution/projected-holdings.md)
- [Testing a new strategy in a shared account](../portfolio/marginal-contribution.md)
