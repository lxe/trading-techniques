# Containing damage from unreadable or unsaved trading state

Treat a missing restriction and a verified empty restriction as different inputs. A parser that discards a malformed release date can turn a restart into permission to sell every share.

## Choosing the scope of the block

Store a schema version, account namespace and checkpoint sequence inside each snapshot. Verify them against the active simulation before applying any positions. A readable snapshot under the wrong key makes the entire account suspect. Block dependent submissions until a verified checkpoint and subsequent executions reconstruct that account.

A malformed lot date with a trustworthy instrument identity has a smaller scope. Retain the rejected record for diagnosis, mark that instrument’s sale availability unknown and continue evaluating independent instruments. If the instrument itself is ambiguous, widen the block.

Check persistence acknowledgments even when the write raises no exception. On a negative acknowledgment, preserve the affected instrument set independently of transient settlement buckets. Keep the restriction active across ordinary date changes. A crash can erase this in-memory warning, so compare durable checkpoint progress with broker executions on every restart.

## Fault injection

Buy 100 units subject to a resale restriction. Corrupt the stored date, return false on save, then place another account’s valid checkpoint under the expected key in separate runs. Attempt a full liquidation in each. Verify that zero affected units sell, the reason identifies the failed check and unrelated instruments are blocked only when the scope warrants it.

Finally restore verified state, reconcile the missing range, save and read it back. After the release date, confirm that a valid sale can proceed. A permanent block would otherwise pass every negative test.

## Research value

2 + 3 + 1 + 1 — Storage failures have different scopes, and routine cleanup can destroy the only warning about unsaved restrictions.

## Project evidence

- [Three persistence faults that must block a resale](../../cases/study-state-quarantine.md)

## Related techniques

- [Recovering fills that disappear from the open-order list](../execution/terminal-ticket-recovery.md)
- [Rebuilding rolling indicators and pending risk state](../simulation/restart-state.md)
- [Restoring unsettled purchase restrictions after a restart](../execution/durable-resale-restrictions.md)
