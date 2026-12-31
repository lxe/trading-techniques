# Tracing settled funds through each purchase

Replay fills against a dated cash ledger to identify which proceeds funded each purchase. Define the settlement calendar, cutoff, funding priority and resale restrictions as inputs. The following model permits purchases with pending proceeds and restricts resale of the affected units before the funding date. These are illustrative accounting assumptions.

1. At each settlement boundary, transfer the unspent amount due from each pending bucket into settled cash. Release funding restrictions whose dates have arrived.
2. On a sale, match lots under a deterministic convention and check eligibility before changing inventory. Credit net proceeds to the bucket for that sale’s settlement date.
3. On a purchase, debit cost plus fees from settled cash first and then from the earliest eligible pending proceeds. Split the acquired quantity by funding source and tag each part with its release date. Reject insufficient funding without leaving a partial debit unless partial execution is explicitly modeled.

## Spending proceeds before settlement

Suppose Monday starts with $2,000 settled and $5,000 due Tuesday. A $4,000 purchase at $100 per share consumes all settled cash and $2,000 from Tuesday’s bucket. Twenty shares are immediately eligible for resale and twenty become eligible Tuesday. Only $3,000 remains to transfer on Tuesday.

Under an eligible-lots-first rule, a Monday sale of 15 shares at $100 uses unrestricted units. If the $1,500 proceeds also settle Tuesday, the pending balance becomes $4,500. Five unrestricted and twenty restricted shares remain until settlement. A sale of ten more on Monday would exceed the unrestricted inventory.

Restart before settlement and process Tuesday’s transfer twice. Require one $4,500 credit and 25 eligible shares. Repeat with Tuesday declared a settlement holiday. The proceeds and restrictions should move together to the next permitted date.

## Keeping independent funding histories separate

An audit can run two historical windows in parallel if each starts from its own declared balances. Keep the window identifier when exporting fills and reset the replay state at each independent start. Preserve execution order within each date. A single date sort of the concatenated fills can fund the second window with proceeds from the first.

For example, an outstanding sale of 800 at the end of the first period must enter the second only in a continuous replay. That replay needs a checkpoint containing open lots, settlement buckets and unspent cash. Independent runs support separate verdicts for each window.

## Research value

1 + 2 + 1 + 1 — A positive cash balance can include proceeds that cannot yet fund the next order.

## Project evidence

- [Lot funding and settlement replay](../../cases/settlement.md)
- [Funding intraday trades with idle cash](../../cases/sweep.md)
- [Two independent settlement histories in one export](../../cases/study-independent-settlement-windows.md)

## Related techniques

- [Replaying lot selection across accounting periods](../tax/lot-replay.md)
- [Computing funding trims on planned positions](../execution/projected-holdings.md)
- [Keeping audit instrumentation reusable across temporary workspaces](../performance/compiled-audit-hooks.md)
