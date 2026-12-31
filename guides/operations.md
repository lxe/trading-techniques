# Operating a trading research swarm

A research swarm is a group of workers that propose, implement and challenge experiments against a shared reference. Its essential record is the comparison. A proposal can change name, a worker can retry and a new build can invalidate a result. Preserve those relationships so the next team can tell what happened.

## Assign the first experiment

Use [role ownership](../techniques/swarm/swarm-roles.md) to give one person or agent the proposal register, one the implementation, one the reference environment and one the independent review. Smaller teams can serialize roles. Record when a check reused the author’s implementation.

For an example, consider expanding a gold and yen breakout to six additional futures markets. The scout records the [hypothesis](../leads/extending-a-gold-and-yen-breakout-to-eight-futures-markets.md) and links the [smaller universe](../leads/gold-and-yen-breakouts-during-carry-unwinds.md). The implementer runs both universes on the same dates and costs. The reviewer checks whether the comparison uses the smaller universe’s new result or a more attractive number from a different run. Preserve both measurements with their conditions.

## Control the queue

| Transition | Required record | What prevents a false promotion |
|---|---|---|
| Proposed to ready | [Frozen question](../techniques/design/frozen-tests.md), mechanism and prior failures | A missing observation clock blocks submission. |
| Ready to running | [Comparison key and attempt](../techniques/swarm/trial-dispatch.md) | Retries cannot consume a second trial identity. |
| Running to measured | [Expected cells and completed cells](../techniques/optimization/sweep-matrix.md) | A worker failure leaves the comparison incomplete. |
| Measured to reviewed | [Adversarial result](../techniques/swarm/adversarial-review.md) bound to the same code and data | A later build cannot inherit a passing review. |
| Reviewed to retained or retired | [Separate execution and research verdicts](../techniques/design/separate-verdicts.md) | A working implementation can still have a failed hypothesis. |

When two workers discover the same paper through different channels, join the [reference family](../techniques/corroboration/citation-families.md) and keep the two discovery records. For practitioner claims, extract [a falsifiable test](../techniques/corroboration/forum-test-mining.md) and reconstruct [trade arithmetic](../techniques/corroboration/trade-table-replay.md). A second website hosting the same file adds no independent observations.

## Recover incomplete work

Inventory [parent and child rollouts](../techniques/swarm/rollout-coverage.md), then [collapse repeated board reads](../techniques/swarm/board-deduplication.md). Join each proposal to its implementation, result and latest review. If a brief says the test passed but the result contains no eligible trades, preserve the brief as an assertion and mark the test inconclusive.

Use the [failure classification](../techniques/swarm/failure-routing.md) to route follow-ups. Reopen a failed study only when a named input, implementation, control or evaluation population has changed. Preserve prior trials in the [selection count](../techniques/validation/trial-counts.md).

## Finding delays

[Measure elapsed time across overlapping jobs](../techniques/swarm/elapsed-work.md) before adding workers. If repeated validation dominates, [share a perturbed market history](../techniques/optimization/paired-store-workers.md) and check that each worker has independent account state.
