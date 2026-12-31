# Modeling cash settlement after consecutive missing equity bars

When terminal corporate-action data are unavailable, a held stock can remain marked forever at its last price. Model a forced cash conversion as a separate sensitivity scenario. An absent bar could also indicate a halt, stale feed or identifier change.

## Counting observable absences

Use the listing’s exchange calendar and a declared data cutoff. For each held stock, count consecutive expected sessions without a usable observation. Advance once per completed availability window, reset on a valid observation and retain the last reliable price. Save the count across restarts. Never scan forward for the final row of a symbol before deciding whether to exit.

In one illustrative model, the second consecutive miss triggers an adverse adjustment of 50 basis points with zero additional fee. With 100 long shares last marked at 40, the modeled exit is 39.80 and cash increases by 3,980. For a short, the adverse cover is 40.20. Without a trustworthy mark, report unresolved inventory.

Route the adjustment through the ordinary position and cash ledger with a distinct event label. Prevent duplicate exits and reconcile any outstanding orders. If the engine temporarily overrides tradability or fees, restore them on both success and error.

## Checking the clock

A holiday between misses contributes nothing. A valid bar between misses cancels the streak. End the replay after one miss and confirm no exit. A daily file’s missing close cannot justify a morning decision unless an independent feed already established the absence then. Compare the scenario against frozen inventory and documented corporate-action proceeds when available.

## Research value

2 + 3 + 1 + 1 — A missing-price policy changes cash availability and can introduce future information through the timing of a synthetic exit.

Reproducibility 1/2 — Count expected sessions between the last bar and the recorded conversion and check the order count.

## Project evidence

- [A two-session gap after the last equity observation](../../cases/study-missing-bar-settlement.md)

## Related techniques

- [Reconstructing ex-date distributions in a raw-price simulation](../data/raw-action-accounting.md)
- [Replaying missed entries and clustered data outages](../validation/outage-injection.md)
- [Testing portfolio conservation independently of the execution engine](../simulation/ledger-conservation.md)
