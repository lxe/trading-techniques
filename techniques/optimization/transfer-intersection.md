# Testing whether the same proposals survive every perturbation

Lock proposal IDs and the original qualification mask. For each alternative execution or account assumption replay the candidate and control together. Form the set of originally eligible IDs that pass every comparison under that change. Intersect those sets using family and ID as the key.

Suppose delay admits A and B, cost admits B and C, and size admits A and C. Each test passes two settings. None passes all three. A bit mask per proposal makes that visible even if different workers produced the tests in different orders.

## Testing the same proposal under every change

Ten minimum-trade settings initially qualified. Nine survived longer delay, nine survived intermediate balances, five survived a broader dip-buying universe and ten survived stronger impact. Five specific settings passed all four. The combined-rule family had five original qualifiers but only one common survivor. The smallest individual count there was two.

A table reporting only marginal counts cannot identify a common survivor. Re-ranking under each perturbation measures how well the researcher could adapt after seeing that scenario.

Store the individual pass masks, verify that every transfer file covers the full proposal set once, then list both the common IDs and the first reason each excluded setting failed. Require identical control changes on both sides of every comparison.

## Research value

2 + 2 + 1 + 1 — Strong marginal pass counts can hide an empty intersection of surviving settings.

Reproducibility 2/2 — Count how many shortlisted settings passed all transfer conditions. Run `python3 examples/optimizer/check.py`.

## Project evidence

- [Intersection of transfer tests](../../cases/optimizer-transfer.md)

## Related techniques

- [Ranking a proposal by its weakest account scenario](../optimization/worst-case-ranking.md)
- [Removing assets and shifting rebalance days](../validation/universe-ablations.md)
- [Genetic search, uniform sampling and the cost of screening out candidates](../../guides/optimizer.md)
