# Replaying tax lot selection across accounting periods

Replay the same chronological executions under different rules for assigning sales to purchases. Keep fill times, prices, quantities and fees fixed. This isolates the effect of matching lots on realized results. Any jurisdiction-specific adjustment belongs in a separate versioned accounting model.

For a long inventory, create one lot per purchase with its acquisition timestamp, fill ID, remaining quantity and unit basis including allocated purchase fees. On each sale, order eligible lots by the chosen rule and break ties by acquisition time and fill ID. Consume the smaller of the remaining sale and the available lot. Allocate sale fees in proportion to the quantity consumed, assigning any rounding residual to the last match. Save the match and reduce both quantities. An unmatched balance is an error unless short inventory is modeled explicitly.

## One sale, two matching rules

Suppose the account acquires 60 units at $10 and 40 at $15, then sells 70 at $12 without fees.

| Rule | Units matched | Basis | Proceeds | Realized | Unrealized at $12 |
|---|---|---:|---:|---:|---:|
| Oldest first | 60 at $10 and 10 at $15 | $750 | $840 | +$90 | −$90 |
| Highest basis first | 40 at $15 and 30 at $10 | $900 | $840 | −$60 | +$60 |

Both paths leave 30 units. Realized plus unrealized profit is zero under each rule. Reconcile that sum to the change in account value before applying any separate liability model.

Serialize remaining lots, pending adjustments and the last accepted execution ID at a reporting boundary. Resume with a later purchase and partial sale. The concatenated match ledger should equal an uninterrupted replay, including the allocation of fees.

## Research value

1 + 2 + 0 + 1 — Partial sales across lots require a persistent history to reproduce realized amounts.

## Method reference

- [IRS Publication 550 on investment income, wash sales and contract marks](https://www.irs.gov/publications/p550)

## Project evidence

- [Tax-lot accounting and year boundaries](../../cases/lots.md)

## Related techniques

- [Preventing duplicate orders during delayed callbacks](../execution/partial-fills.md)
- [Separating spread, slippage and borrow](../execution/cost-ladder.md)
- [Reconstructing ex-date distributions in a raw-price simulation](../data/raw-action-accounting.md)
- [Accelerating decimal accounting with scaled integers](../simulation/scaled-decimal-ledger.md)
- [Comparing arithmetic fixed-capital estimates with account replays](../validation/constant-capital-proxy.md)
