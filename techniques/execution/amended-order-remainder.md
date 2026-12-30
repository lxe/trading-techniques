# Recomputing working quantity after an order amendment

An amendment changes the requested order size. It can leave every prior execution unchanged. To calculate the new remainder, first establish whether the broker reports a revised lifetime total or the open quantity alone. Match the report to the correct order version, instrument and unit convention.

For a revised total `Q` and confirmed cumulative fill `F` in the same signed units, the working quantity is `Q − F`. A replacement ticket that reports only its own open quantity starts a new accounting interval. Link both identifiers and keep the original fills in the account ledger. Keep the strategy’s desired holding separate from a broker’s order amendment.

## Three meanings of a size change

Assume a sale of 100 has already filled 40. The next report could represent any of these events.

| Event | Current total | Filled in current units | Still working |
|---|---:|---:|---:|
| Increase total sale to 150 | −150 | −40 | −110 |
| Reduce total sale to 50 | −50 | −40 | −10 |
| One new share for two old shares | −50 | −20 | −30 |

The last two rows have identical new totals. Only an independently confirmed unit conversion justifies changing historical quantities. Multiplying the first row’s 40 filled shares by 1.5 fabricates 20 executions. An account with 110 shares left would then appear to require a second sale of 20 to reach zero.

Match the ticket’s cumulative fill to the amendment sequence before replacing the local value. If the ticket is unavailable, stale, opposite in sign or larger than the revised total, hold replacement orders for reconciliation. Run all three examples with the old acknowledgment arriving late, then repeat the new report. Confirm unchanged cash across ordinary amendments and one application of each actual fill.

## Research value

3 + 3 + 2 + 1 — An amendment and a reverse split can leave the same order total with different quantities still working. Replay each change against fills in the units used at that time.

Reproducibility 2/2 — Run `python3 examples/execution/benchmark.py demo` and inspect `amendment`. It compares a defect and its repair on synthetic events.

## Project evidence

- [Distinguishing revised requests from converted quantities](../../cases/study-amended-order-remainder.md)

## Related techniques

- [Rebasing open orders and cumulative fills across a split](../execution/split-open-orders.md)
- [Preventing duplicate orders during delayed callbacks](../execution/partial-fills.md)
- [Reconciling quantities and total exposure](../execution/aggregate-reconciliation.md)
