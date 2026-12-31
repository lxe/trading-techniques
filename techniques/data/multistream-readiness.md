# Validating each input before caching a daily curve signal

A futures curve signal may consume a front price, a deferred price and a contract identifier published on separate schedules. A timestamp for the last successful function call cannot establish that every required series advanced.

## Recording completion

Track the observation date and availability timestamp for each input. At the decision cutoff, reject future observations and unpublished updates. Apply an independent age limit to each series, then verify the prices refer to the expected expiries and satisfy the permitted time difference. A current identifier for a newly rolled contract cannot validate an older price from a different expiry.

Build the candidate history in temporary storage. Publish a completed cache entry only after the required window and identities pass. Store the input dates with the result and recheck them even on a cache hit. Return an explicit unavailable status on a failed read, with a separately defined exposure policy. A legitimate zero signal from complete data may be cached. A transient failure mapped to zero exposure must remain eligible for retry.

## Stale leg and transient outage

Give a cache entry today’s completion date, a one-day-old front price, a twelve-day-old deferred price and a one-day-old identifier. Under a seven-calendar-day limit the deferred price fails. Rotate the twelve-day delay across all inputs and test ages seven and eight independently.

Next, raise an exception on the first read and supply a complete panel on the next eligible call that day. Count history requests and verify that the completion date advances only after validation. Compare the recovered result with a clean evaluation on identical data.

## Research value

2 + 3 + 1 + 1 — An aggregate completion flag can hide a stale contract leg or turn a transient read failure into a full day of missing signals.

Reproducibility 1/2 — Compare the three input ages with the threshold and trace completion across the two history calls.

## Project evidence

- [A stale deferred price despite a current completion date](../../cases/study-multistream-readiness.md)

## Related techniques

- [Keeping futures signals on identifiable contracts](../data/contract-identity.md)
- [Testing history queries at the decision clock](../data/history-boundary.md)
- [Invalidating binary market caches when inputs change](../data/market-cache-freshness.md)
