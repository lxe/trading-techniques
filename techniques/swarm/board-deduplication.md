# Deduplicating shared-board observations and revisions

A shared board read can contain every earlier message. Store the board identity and sequence number as the message key. Keep each observation separately with its capture time, record format and normalized text fingerprint.

## Merge rules

1. Prefer a structured message over a truncated display excerpt. Preserve the excerpt as an observation and flag disagreements beyond truncation.
2. When two structured records with the same key differ, preserve both and check for edits, cross-board collisions or decoder errors before using either result.
3. Collapse repeated reads of the same message. Keep replies with different sequence numbers separate, even when they quote the entire proposal.
4. Link an updated verdict to the earlier one. A later reversal belongs in the research history alongside the original test.

For example, a proposal appears in its author’s post receipt, in two workers’ board reads and inside one reviewer’s quoted reply. There are four observations, two messages and one proposed experiment. A second implementation is independent evidence only if a different execution and result can be identified.

Validate that the distinct-message count is unchanged when the collector rereads a snapshot. Reordering the input files must preserve the chosen record and every unresolved conflict.

## Research value

1 + 2 + 0 + 1 — A stable message identity prevents repeated polling from looking like many independent confirmations.

## Project evidence

- [Counting tool observations and distinct board messages](../../cases/rollout-recovery.md)

## Related techniques

- [Recovering research handoffs across agent rollouts](../swarm/rollout-coverage.md)
- [Handing a proposal to a backtest worker without losing its identity](../swarm/trial-dispatch.md)
- [Counting independent studies across papers, repositories and forum threads](../corroboration/citation-families.md)
