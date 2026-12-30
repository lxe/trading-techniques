# Releasing a protective allocation after a data gap

A protective allocation can remain active when its original trigger cannot be recomputed. Store the active limit, activation event, affected instruments, minimum hold period and the evidence required to release it. Evaluate release independently of whether there is enough data to calculate a new entry.

## A missing session at a weekend boundary

Suppose a policy enters protection below 93% of a 200-session mean. It releases only after a later completed session closes at or above 96% of that session’s mean and a fresh opening price confirms recovery. A separate rule caps a volatile allocation at 15% of equity while protection is active.

On Thursday a price of $90 against a $100 mean activates the restriction. Thursday later closes at $97. Friday is a scheduled session, but its official close never arrives. After a Monday restart the opening price is $98. Thursday cannot certify Friday. Retain the 15% cap even if restoring the incomplete history yields only 199 observations. If the account has $25,000 in this allocation against $100,000 equity, $10,000 of exposure still needs to be removed, subject to executable prices and pending sales.

Determine the required confirmation date from the exchange calendar before reading the price series. Compute its historical mean using the data that belong to that session. A provisional quote on Monday must not lower Friday’s recovery threshold.

## Independent markets and durable protection

A continuously traded asset can fall while its listed proxy is closed. Persist the protective instruction immediately and preserve the observed time, price units and instrument mapping. Cancel pending increases, then reconcile again when the proxy can trade. Keep reporting actual exposure until liquidation is confirmed.

Test a missing session and an actual exchange holiday separately. Remove the live reference during a restart, supply a stale close that would permit release, then restore the required valid close below the threshold. None of those events should release the cap. As a positive control, restore a qualifying close and a fresh confirming price. Only then should ordinary sizing resume.

## Research value

2 + 3 + 1 + 1 — A missing session can turn a saved crash limit into permission to buy before any confirming market observation arrives.

Reproducibility 2/2 — Run `python3 examples/execution/benchmark.py demo` and inspect `risk_release`. It compares a defect and its repair on synthetic events.

## Project evidence

- [Out-of-order fills and incomplete restoration](../../cases/callbacks.md)
- [Recovery of inverse positions and intraday history](../../cases/restart.md)

## Related techniques

- [Giving protective reductions priority over turnover rules](../execution/risk-cuts.md)
- [Rebuilding rolling indicators and pending risk state](../simulation/restart-state.md)
- [Testing history queries at the decision clock](../data/history-boundary.md)
