# Comparing fixed borrowing with actual daily funding needs

A fixed borrowing arrangement charges for the amount committed even on days the strategy has no deficit. Compare it with borrowing on demand using the same sequence of cash needs before applying any tax assumptions.

## Rebuild the daily borrowing path

Record each day’s financing requirement D after reserving restricted cash, the fixed amount F, the fixed annual rate f, the on-demand rate m and the yield y actually available on idle borrowed cash. For constant rates and a common day-count basis, the annualized cost amounts for that day are

```text
on_demand = m × D
fixed = f × F − y × max(F − D, 0) + m × max(D − F, 0)
```

Multiply by the elapsed year fraction, including weekends and holidays under the chosen accrual convention. Add origination, renewal and early-close costs on their actual dates. If idle cash cannot earn the assumed yield, reduce the credit accordingly.

For a hypothetical $10,000 commitment at 5%, a 7% floating rate and 3% idle yield, the break-even utilization below the commitment is (5% − 3%) divided by (7% − 3%), or 50%. A constant $2,000 need costs $140 annually on demand. Fixed borrowing costs $500 less $240 of idle yield, or $260.

Repeat with a $10,000 need on one-fifth of equal-length days and zero on the others. The mean need is unchanged. Now stress days with borrowing above the commitment, variable rates and uninvestable reserves. Choose the commitment using only earlier observations. Report each model’s financing expense before and after any simulated charge differences so a lower headline rate cannot conceal a higher carrying cost.

## Research value

2 + 2 + 1 + 1 — Borrowing frequency and unused proceeds can reverse a fixed-versus-floating comparison even before tax assumptions enter.

## Project evidence

- [Financing costs under intermittent borrowing](../../cases/study-financing-utilization.md)

## Related techniques

- [Isolating the value of liquid reserves](../portfolio/cash-funding.md)
- [Testing account size with discrete positions](../portfolio/scale-ladder.md)
- [Separating spread, slippage and borrow](../execution/cost-ladder.md)
