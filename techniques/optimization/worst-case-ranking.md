# Ranking a proposal by its weakest account scenario

Rank a strategy by its weakest comparison when it must work across several account sizes and execution models. Give every candidate the same matrix. A missing cell leaves the candidate unranked until the replay succeeds.

Recompute the control separately at each combination of account size and cost model. Subtract its annual log growth and penalize incremental volatility, drawdown, worst-day losses and annual reversals. Take the minimum penalized value over the matrix. Preserve the per-case values so a binding case can be identified.

For each calendar year compute the candidate’s growth minus the matching control’s growth. If the worst difference is −0.04, a one-fifth penalty subtracts 0.008 from that cell. Apply the other predeclared risk charges in the same units. Store the smallest score together with its account size and cost level.

A proposal scores 0.012, 0.009, 0.008 and −0.001 across four accounts. Its mean is positive but its worst case is negative. A second proposal scoring 0.003 throughout outranks it. In the whole-account search the worst annual shortfall incurred a charge of one fifth of its magnitude before taking the minimum.

## Separating the ranking from acceptance

A single broken input can dominate the minimum, and changing the matrix after seeing failures changes the objective. A penalty also allows growth to compensate for a risk increase that a hard constraint would forbid.

Verify the minimum against the saved row-level scores. Repeat with the control in both arms and assert zero in every cell. Report how many candidates pass all separate risk inequalities regardless of the ranking statistic.

## When a stress period also changes the price of trading

Keep calendar period and assumed cost in separate columns. If the oldest period is also the only one with double costs, its minimum describes that joint scenario. Compare periods at a common cost before drawing conclusions about how the market regime affected the strategy.

## Research value

1 + 2 + 0 + 1 — Ranking on the weakest scenario exposes dependence on one favorable account model.

## Project evidence

- [The worst historical regime also used higher costs](../../cases/study-regime-comparison.md)
- [Minimax search with four matched accounts](../../cases/optimizer-native.md)

## Related techniques

- [Scoring insurance separately from growth](../validation/risk-objective.md)
- [Auditing a surrogate by replaying rejected proposals](../optimization/screen-recall.md)
- [Testing whether the same proposals survive every perturbation](../optimization/transfer-intersection.md)
- [Genetic search, uniform sampling and the cost of screening out candidates](../../guides/optimizer.md)
