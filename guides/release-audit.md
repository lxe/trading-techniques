# Auditing a portfolio change before release

A new allocation changes how existing holdings, hedges and restrictions interact. Keep a frozen baseline and a candidate with the new allocation disabled. Compare their decision and execution records on identical inputs before measuring the active candidate. The [reference replay](../techniques/simulation/differential-replay.md) helps locate the earliest changed event.

## Inputs and activation

[Inspect calendar branches](../techniques/validation/calendar-literal-audit.md) and move a data release across a decision boundary. Repeat the test with an existing cache. A [stale curve input](../techniques/data/multistream-readiness.md) should prevent the dependent calculation, and [changed product eligibility](../techniques/execution/product-eligibility-cache.md) should invalidate an earlier allocation even if the signal weights have stayed constant.

## Portfolio limits

Turn on the allocation during a simulated shock. [Combine opposite index exposures](../techniques/portfolio/opposite-proxy-netting.md) and [check group limits on the final portfolio](../techniques/portfolio/post-blend-risk-cap.md). Record both the requested weights and actual holdings. If a sale cannot execute, [reserve the restricted inventory and outstanding purchases](../techniques/execution/locked-budget-reallocation.md) before reducing the remaining positions.

## Changes to an existing portfolio

Enable the new allocation with no eligible names. If the old strategy trades differently, inspect [shared buying power](../techniques/portfolio/idle-headroom.md). A new stock basket can also [trigger repairs on the wrong schedule](../techniques/execution/schedule-ownership.md). When a hedge changes, verify [funding after netting](../techniques/portfolio/hedge-funding-transfer.md) and [capacity to fill both legs under stress](../techniques/portfolio/paired-risk-limits.md).

## Interruption and recovery

Stop the simulator after a partial purchase and suppress the fill notification. [Recover the ticket](../techniques/execution/terminal-ticket-recovery.md) on restart. Repeat with a corrupted checkpoint and verify the [scope of the trading block](../techniques/simulation/state-quarantine.md). Once state is trustworthy, [replay unchanged checks and one small price increase](../techniques/validation/repeated-protective-sweep.md) to detect both excess trading and a disabled risk check.

## Accounting coverage

For a [ranked loss substitution](../techniques/tax/harvest-substitution.md), track which proposed replacements actually filled. Use the resulting trades to [check for overlapping exposures](../techniques/tax/offsetting-position-audit.md) at the resolution the records support. A [fixed lot replay at twice the quantity](../techniques/tax/proportional-lot-replay.md) checks loss matching separately from selection and sizing. Record missing data and unexercised branches alongside failures so the report identifies which claims remain untested.
