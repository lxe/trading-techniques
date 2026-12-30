# Rebuilding rolling indicators and pending risk state

A restart must recover both the orders still affecting the account and the observations needed for the next decision. Save a versioned snapshot with its event sequence, strategy configuration, last completed rebalance, active risk limits and their timestamps, working order IDs, cumulative executions and rolling feature inputs.

## Restoring a decision boundary

1. Reject a future-dated or incompatible snapshot. Restore the latest complete snapshot no later than the replay boundary. Prevent scheduled entries from running during recovery.
2. Reconcile broker positions, open orders and recent executions against the saved sequence. Deduplicate overlapping fills. Retain unresolved cancellations and protective instructions until the underlying exposure is reconciled.
3. Fetch overlapping historical bars completed by the recovery time. Merge by instrument, exchange session and checkpoint. Resolve differing versions by their availability at that time. Rebuild indicators in chronological order and evaluate readiness separately for each dependent decision.
4. Resume after the last processed event. Reconcile missed protective actions against current holdings before allowing new risk. Missing history should leave dependent entries disabled and any existing protection intact.

## Restarting at noon

Suppose a strategy compares each of 11 daily checkpoints with that same checkpoint over 20 prior sessions. A noon snapshot can contain 220 prior values plus five current observations. The current observations belong in a separate buffer until the session is eligible. Mixing them into the comparison would partly normalize today’s move against itself.

Drop one saved observation and require the history refill to repair it. Repeat with an early close that genuinely lacks afternoon observations. Apply the stated missing-session rule rather than manufacturing a bar. Compare the first eligible band, protective target and order sequence with uninterrupted replay. Repeat recovery twice around a partial fill and verify that neither history nor holdings advance twice.

## Research value

1 + 3 + 1 + 1 — A recovered account can repeat trades or lose pending obligations after a restart.

## Project evidence

- [Recovery of inverse positions and intraday history](../../cases/restart.md)
- [Out-of-order fills and incomplete restoration](../../cases/callbacks.md)

## Related techniques

- [Breakout bands by time of day](../signals/checkpoint-breakout.md)
- [Preventing duplicate orders during delayed callbacks](../execution/partial-fills.md)
- [Replaying missed entries and clustered data outages](../validation/outage-injection.md)
