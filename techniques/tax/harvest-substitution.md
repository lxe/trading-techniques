# Keeping a ranked basket invested during loss harvesting

A simulated loss sale changes both tax timing and stock selection. Save a ranked reserve list when the portfolio is formed so a later sale can use an eligible replacement without reranking on information that arrived after formation.

## Constructing a substitution

For example, select 30 stocks each quarter and retain ranks 31 through 45 in order. On the first eligible November session on or after the 20th, scan held names in a fixed order. In this illustrative policy, exclude names shared with another strategy, positions with invalid marks and names traded during the preceding 30 calendar days. Screen the remaining long positions for a loss of at least 10% relative to average cost.

For each candidate, take the highest-ranked available substitute outside current holdings and other components, checking its tradability and recent sale history. Reserve that substitute once and transfer the outgoing target weight. If no substitute qualifies, keep the original allocation and record the reason.

## Separating the decision from the tax result

A stock bought at 100 on October 1 and marked at 80 on November 20 clears the loss and age filters. If rank 31 is already held elsewhere and rank 32 is halted, use rank 33. Try two simultaneous losers with only one available replacement. Exactly one should change.

Track proposed swaps apart from actual purchases and sales. Replay individual lots, fees and later reacquisitions through the same terminal date as the unchanged basket. An average-cost loss can include profitable lots, and a backward-looking screen cannot determine how future purchases affect modeled loss recognition. Report pretax tracking differences alongside the tax calculation.

## Research value

2 + 2 + 1 + 1 — A frozen replacement queue isolates the selection rule and exposes trades that never become eligible realized losses.

## Project evidence

- [Replacing one loser in a quarterly basket](../../cases/study-harvest-substitution.md)

## Related techniques

- [Testing the incremental effect of loss-harvesting frequency](../tax/harvest-frequency.md)
- [Preventing reuse of replacement units across loss matches](../tax/replacement-capacity.md)
- [Separate entry and retention ranks](../signals/rank-retention.md)
