# Recovering research handoffs across agent rollouts

Build a coverage table before reading individual research conclusions. Start from the authorized research root and follow both parent and spawner links. Deduplicate by conversation ID and reject anything outside the approved project scope. A child may identify itself only as “self”, so use its assignment and handoff to infer its role. Mark unresolved assignments instead of guessing.

## What to count

For each role, record the number of steps, tool calls, decoded reports, referenced proposals and result artifacts. A search result containing fifty URLs is one tool observation. A child’s summary of those URLs is a second observation of the same work. Neither measures the number of independently reproduced experiments.

Examine roles with tools but no final report. A worker may have written a test, posted to a shared board or returned a finding only to its parent. Link the proposal to the authored artifact and disposition. A tool invocation with no corresponding result proves only that a call was attempted.

## Connecting a decision to a revision

A search over tool output can find a profitable run and miss the later explanation for discarding it. Trace the hypothesis through the written handoff, the changed lines, the first review and any follow-up revision. Search comments for the intended exception. Check the effective condition in code before describing that exception as implemented.

In one release, the portfolio gained extra room for a hedge and a larger target for Treasury futures. The review split those changes. The next revision restored the previous bond target and kept the hedge correction. A summary based on either the original success message or the later rejection alone would misstate what changed.

## Check the extraction

Choose a known multi-agent finding. Verify that the proposal, implementation, adversarial response and later decision are connected, then count missing stages across the inventory. Keep raw payloads in the restricted workspace. Publish the technical mechanism, limits and verified result without private dialogue or local locators.

## Research value

2 + 2 + 2 + 1 — Recovering child briefs catches missing work that a final-message or board-only scan systematically excludes.

## Project evidence

- [A bond allocation was reversed while a hedge correction survived](../../cases/study-component-rollback.md)
- [Counting tool observations and distinct board messages](../../cases/rollout-recovery.md)

## Related techniques

- [Measuring overlapping agent work without double-counting time](../swarm/elapsed-work.md)
- [Assigning research agents by decision and artifact](../swarm/swarm-roles.md)
- [Reconciling renamed hypotheses across independent research logs](../design/hypothesis-identity.md)
- [Counting independent studies across papers, repositories and forum threads](../corroboration/citation-families.md)
