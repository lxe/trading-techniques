# Retrying rejected exits without duplicating orders

An exit instruction describes the exposure that must be removed. A broker request is one attempt to carry it out. Persist the instruction independently so a rejected attempt cannot silently cancel the protection or trigger an unbounded loop of new orders.

## State carried across callbacks

Store the account, instrument, owner, protective quantity limit, effective time and revision. For each attempt record the client ID, eventual broker ID, reserved quantity, terminal reason and whether a definite rejection has been counted. Keep a retry counter and next eligible time for the instruction.

- Reserve shares and the attempt ID before submission. If a rejection arrives inside the call and is repeated on the returned ticket, count one failure. Queue the next evaluation outside the submission stack.
- When the strategy requests a cancellation, leave the order reserved until its final status is reconciled. A confirmed intentional cancellation consumes no rejection allowance. A lost response calls for checking executions and holdings before resubmission.
- On a retry, recompute the residual from current positions and pending orders. Preserve any unfilled obligation through a restart, market closure or stale price. Clear the instruction when the required reduction has occurred or when an authorized decision explicitly supersedes it.

## A stronger exit during backoff

For a test policy, allow three definite rejections per fifteen minutes. Start with 190 shares and a ceiling of 170. Reject a sale of twenty at 09:35, 09:36 and 09:37. At 09:38 change the ceiling to zero. The full exit must remain actionable. Give the stronger instruction its own bounded priority allowance or escalate it explicitly while observing any account-wide rate limit. Repeating the identical zero ceiling every minute must never reset the allowance.

Run the same sequence with callbacks before and after the submit response. Duplicate each rejection and insert an unrelated buy request. Assert the same attempt count in both traces and inspect which risk constraint actually blocks the unrelated order. If the lesser instruction remains active instead, advance the clock to the next permitted retry and require progress. A test that ends at the third rejection misses permanent stalls.

## Research value

2 + 3 + 2 + 1 — Counting each rejection once and preserving stronger exit instructions avoids both recursive submissions and permanently stranded risk.

Reproducibility 2/2 — Run `python3 examples/execution/benchmark.py demo` and inspect `retry_budget`. It compares a defect and its repair on synthetic events.

## Project evidence

- [Out-of-order fills and incomplete restoration](../../cases/callbacks.md)
- [Net positions and risk-reducing orders](../../cases/orders.md)

## Related techniques

- [Preventing duplicate orders during delayed callbacks](../execution/partial-fills.md)
- [Giving protective reductions priority over turnover rules](../execution/risk-cuts.md)
- [Separating a short cover from a new long position](../execution/short-covers.md)
