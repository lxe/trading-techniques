# Matching liquidation assumptions across strategy comparisons

An active strategy that realizes gains each year and a benchmark that defers sales can finish with different unpaid obligations. Compare both under the same terminal convention. Report marked wealth before hypothetical liquidation separately from net proceeds after closing positions and settling the model’s remaining charges.

## Reconstruct the benchmark

For an annual approximation, choose total returns that include distributions. Track the amount of each distribution reinvested after the simulated payment. A reinvestment increases modeled acquisition cost even though the gross return already contains the distribution.

Suppose a synthetic benchmark starts at $1,000. Its one-year total return is 10%, including a $20 distribution. A hypothetical 25% charge on that distribution leaves $15 to reinvest. The marked account ends at $1,095 after deducting the $5 payment. Its updated acquisition cost is $1,015.

With no sale costs, liquidation realizes $80 relative to that cost. A hypothetical 20% charge leaves $1,079. Charging on the entire $95 increase instead would tax the $15 reinvestment again in this model. Adding the $20 payout to the gross return would make the opposite error.

## Test symmetrical exits

Close the active portfolio and the benchmark on the same executable date. Include exit costs, outstanding liabilities and the modeled treatment of losses. A final-year loss with no available offset should not generate spendable cash unless the scenario explicitly supplies it.

Run a zero-charge control in which both liquidated values equal marked values less execution costs. Compare the annual approximation with a dated distribution replay when actual payments are irregular. If the rankings change when terminal sales are omitted, report the dependence on the liquidation assumption.

## Research value

1 + 2 + 1 + 0 — Comparing realized proceeds with an unliquidated benchmark can reverse the ranking even when both reported account balances are correct.

## Project evidence

- [Annual benchmark model with a terminal sale](../../cases/study-liquidation-comparator.md)

## Related techniques

- [Replaying tax lot selection across accounting periods](../tax/lot-replay.md)
- [Testing portfolio conservation independently of the execution engine](../simulation/ledger-conservation.md)
- [Separating a signal from passive exposure](../design/matched-controls.md)
