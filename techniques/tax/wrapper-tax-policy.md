# Assigning tax rules to the instrument actually held

Two instruments can track the same asset while a simulation treats their gains differently. Resolve the instrument and the applicable policy before opening a lot. A label such as “crypto exposure” is too broad to determine whether a later loss should enter replacement matching.

Keep an effective-dated table of instrument identity, legal form assumed by the scenario, recognition method, matching eligibility and replacement group. Record the policy version on each opened slice. If an order reverses an existing holding, close the old lot under its own classification and resolve the remaining opening quantity independently.

Apply the eligibility rule in both directions. An excluded loss should never initiate matching, and an excluded purchase should never supply matching capacity. Grouping positions together for exposure reporting must not implicitly authorize matching across instruments or accounts.

## Identical exposure paths under different policies

Suppose an illustrative policy excludes direct spot holdings and includes fund shares. In two isolated runs buy 100 units at $30, sell at $25 and repurchase at $26 five days later. With no other eligible holdings, the direct position recognizes a $500 loss. The fund defers $500 into the new purchase, raising its per-unit basis to $31.

Check the two remaining bases and the recognized amounts. Then route only the second opening through an instrument excluded by the scenario and ensure it cannot absorb the first loss. Compare equivalent instruments across policy versions explicitly. If the table lacks a supported classification, report the missing assumption instead of deriving it from a ticker prefix.

## Research value

2 + 2 + 1 + 1 — Grouping instruments by underlying can transfer deferrals between positions with different modeled recognition rules.

## Method reference

- [US Code section 1256 on year-end valuation of eligible contracts](https://www.law.cornell.edu/uscode/text/26/1256)

## Project evidence

- [Separate matching behavior for direct and fund positions](../../cases/study-wrapper-tax-policy.md)

## Related techniques

- [Preventing reuse of replacement units across loss matches](../tax/replacement-capacity.md)
- [Choosing a contract at entry with lagged funding data](../tax/causal-contract-routing.md)
- [Keeping futures signals on identifiable contracts](../data/contract-identity.md)
