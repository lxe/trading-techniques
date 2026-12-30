# Recovering research handoffs across agent rollouts

Build a coverage table before reading individual research conclusions. Start from the authorized research root and follow both parent and spawner links. Deduplicate by conversation ID and reject anything outside the approved project scope. A child may identify itself only as “self”, so use its assignment and handoff to infer its role. Mark unresolved assignments instead of guessing.

## What to count

For each role, record the number of steps, tool calls, decoded reports, referenced proposals and result artifacts. A search result containing fifty URLs is one tool observation. A child’s summary of those URLs is a second observation of the same work. Neither measures the number of independently reproduced experiments.

Examine roles with tools but no final report. A worker may have written a test, posted to a shared board or returned a finding only to its parent. Link the proposal to the authored artifact and disposition. A tool invocation with no corresponding result proves only that a call was attempted.

## Check the extraction

Choose a known multi-agent finding. Verify that the proposal, implementation, adversarial response and later decision are connected, then count missing stages across the inventory. Keep raw payloads in the restricted workspace. Publish the technical mechanism, limits and verified result without private dialogue or local locators.

## Research value

2 + 2 + 2 + 1 — Recovering child briefs catches missing work that a final-message or board-only scan systematically excludes.

## Project evidence

- [Counting tool observations and distinct board messages](../../cases/rollout-recovery.md)

## Related techniques

- [Assigning research agents by decision and artifact](../swarm/swarm-roles.md)
- [Reconciling renamed hypotheses across independent research logs](../design/hypothesis-identity.md)
- [Counting independent studies across papers, repositories and forum threads](../corroboration/citation-families.md)
