# Testing portfolio conservation independently of the execution engine

Reconstruct the account from raw executions and independent marks to detect errors shared by two versions of the same engine. For a single-currency cash ledger with immediate cash recognition, begin with known starting balances and replay events in settlement-model order. Use positive quantities for purchases and negative quantities for sales.

```text
on fill:           units[symbol] += signed_quantity
                   cash -= signed_quantity × fill_price × multiplier + fee
on distribution:   cash += eligible_signed_units × payout_per_unit
on financing:      cash -= charge
on external flow:  cash += signed_flow
at checkpoint:     equity = cash + sum(units × mark × multiplier)
```

Use the holdings on the model’s entitlement date for distributions and post the cash on the payment date. Negative eligible units create a debit under a short-payment model. Compare the independently reconstructed quantities, cash and equity after each event. If the account separates unsettled receivables or marks futures through variation margin, add the corresponding ledger events before applying the identity.

## Cash reconciliation

Suppose an account starts with $10,000, buys 20 shares at $100, earns $0.25 per share and sells five at $105. Each order costs $1. Net trade spending is $1,475. Cash is $10,000 − $1,475 − $2 + $5 = $8,528. At $104 the remaining 15 shares are worth $1,560, giving $10,088 of equity.

Test by duplicating a charge only in the engine and separately reversing a trade sign. The first failed comparison should identify the affected event. If both paths read the same faulty fee, conservation alone cannot detect it. Recompute fees independently to test the schedule as well.

## Research value

0 + 3 + 0 + 1 — Reconciling each cash and position change isolates money created or lost by accounting.

## Project evidence

- [Testing portfolio conservation independently of the execution engine](../../cases/study-ledger-conservation.md)

## Related techniques

- [Checking accelerated simulation against a reference](../simulation/differential-replay.md)
- [Reconciling quantities and total exposure](../execution/aggregate-reconciliation.md)
