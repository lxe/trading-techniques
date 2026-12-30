# Blocking duplicate orders when open orders cannot be read

When an open-order query fails, the execution engine no longer knows how much of the target is already working. Keep the last known orders reserved and suspend new submissions for the affected account. This includes retry loops that would normally liquidate a position immediately. Surface the unresolved exposure and the time since the last reliable snapshot.

## One gate for every submission route

Start recovery in an unknown state. Fetch all pages of open orders and validate account, identifiers and coverage before replacing any local records. A complete response containing zero orders is a valid input. A timeout, truncated response or ambiguous null leaves the state unknown. Do not prune a local order simply because it was absent from an incomplete response.

Continue recording fills during the outage. Persist outstanding protective targets. Once a complete response arrives, adopt unfamiliar orders, reconcile terminal tickets and bring holdings and executions to a consistent sequence boundary. Only then reopen the submission gate and recompute remaining work. Check this gate again at the final dispatch step so a direct call cannot bypass a failed refresh. Serialize the check and reservation with account updates.

## An exit already accepted

A model holds 700 shares and requests a sale of 700. Before the broker acknowledgment reaches the strategy, the next position check times out reading orders. A second sale could leave the account short 700. Exercise the normal rebalance, emergency reduction and direct submission routes during the outage. All three should stop before dispatch.

On recovery, return an existing sale of 700 and check that the engine adopts it without resubmitting. Repeat with 250 sold and 450 still working. If cancellation of that remainder is later confirmed with no additional fills, holdings of 450 require exactly one new sale of 450. Record each transition so that a permanently blocked exit is visible in the test results.

## Research value

2 + 3 + 1 + 1 — A failed open-order query can turn a protective liquidation into a duplicate sale through an unguarded retry route.

Reproducibility 2/2 — Run `python3 examples/execution/benchmark.py demo` and inspect `invisible_exit`. It compares a defect and its repair on synthetic events.

## Project evidence

- [An open-order timeout during liquidation](../../cases/study-broker-query-failure.md)

## Related techniques

- [Preventing duplicate orders during delayed callbacks](../execution/partial-fills.md)
- [Retrying rejected exits without duplicating orders](../execution/protective-retries.md)
- [Rebuilding rolling indicators and pending risk state](../simulation/restart-state.md)
