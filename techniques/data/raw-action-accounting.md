# Reconstructing ex-date distributions in a raw-price simulation

When holdings are marked at raw prices, recognize a cash distribution separately so the ex-date price drop does not appear as an uncompensated loss. An adjusted total-return series may already contain that distribution. Pick a single accounting basis for each return stream.

## Resolve the event and eligible quantity

Prefer an identified cash action with an amount, currency, ex-date and payment date. If only adjustment factors are available, first verify their direction and whether they isolate distributions from splits. Under one specific convention, the pre-event factor f, post-event factor g and previous session’s raw close C imply

```text
cash per eligible share = C × (1 − f/g)
```

This formula requires a positive g and both factors on the same share basis. Preserve the unrounded inputs, apply the source’s rounding rule and check against a known action. A missing factor file leaves coverage unknown. Stop the affected replay on unsupported combined actions instead of inventing a cash dividend.

## Post the ledger entries once

For an illustrative ordinary cash dividend, capture signed shares held at the prior eligible session close. Use the exchange calendar to find that close across weekends and holidays. Apply the actual entitlement terms for other action types. A purchase after the entitlement cutoff does not earn that event.

- On the ex-date, add eligible quantity times cash per share to a receivable. A short position creates a payable under this model. Include the signed balance in equity but exclude unpaid income from spendable cash.
- At payment, transfer the signed amount to cash and clear the balance. Book any withholding separately. If payment timing is unknown, flag it rather than treating the ex-date as a verified payment.
- Persist the action ID, entitlement, amount and posting stage across restarts. Replaying a payment must not credit income twice.

With C = 100, f = 0.995 and g = 1, 240 eligible shares earn 120. A raw opening price of 99.50 lowers the holding value by 120, exactly offsetting the receivable. A pure two-for-one split should instead double quantity and halve the unit basis without creating dividend income.

## Research value

1 + 2 + 1 + 0 — A split or dividend applied twice can create an apparent return with no economic gain.

## Project evidence

- [Reconstructing ex-date distributions in a raw-price simulation](../../cases/study-raw-action-accounting.md)

## Related techniques

- [Replaying lot selection across accounting periods](../tax/lot-replay.md)
- [Testing history queries at the decision clock](../data/history-boundary.md)
