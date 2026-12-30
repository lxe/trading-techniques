# Testing whether a futures substitution is executable

A fund-to-futures comparison starts with a target exposure and a specific listed contract. A model that simply reclassifies the fund’s gains assumes that every target can be matched without changing fills, collateral, tracking error or trading costs.

## Build a substitution ladder

Start with the fund-only replay. Then permit substitutions in one market at a time. At every decision retain the effective contract month, multiplier, current executable quote, currency conversion, expiry, margin assumptions and target economic exposure. Test each starting balance independently.

Suppose a simulated account has $120,000 and targets 12% exposure to a market. One contract represents $18,000. The target is $14,400. If the allocation is a hard cap, no contract fits. Rounding to the nearest contract instead gives 15% exposure. With $600,000 and the same target weight, exactly four fit. A fractional contract estimate can illustrate the desired exposure, but it cannot establish implementability at the smaller balance.

## Attribute the difference in terminal wealth

1. Compare the fund and actual whole-contract returns before modeled taxes. Track rejected orders and time spent below target. If the strategy permits a residual fund position, charge its trades separately.
2. Reconcile variation cash, collateral yield, margin calls, spreads, commissions and rolls. If contract prices already contain the change in futures basis, do not subtract that same price change again as a separate carry charge.
3. Apply scenario-specific tax assumptions to each realized path. As a diagnostic, repeat with identical treatment of both instruments.

Vary collateral yield and bid–ask costs independently. A high result for a combination that fails the quantity or collateral test belongs in an infeasible scenario table. It must remain ineligible for selection.

## Research value

1 + 2 + 1 + 1 — An attractive modeled futures substitution may be impossible once the minimum contract exceeds the target allocation.

## Project evidence

- [Contract granularity and collateral in substitution scenarios](../../cases/study-contract-feasibility.md)

## Related techniques

- [Keeping futures signals on identifiable contracts](../data/contract-identity.md)
- [Switching between proxies without doubling exposure](../execution/instrument-migration.md)
- [Testing account size with discrete positions](../portfolio/scale-ladder.md)
