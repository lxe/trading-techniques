# Invalidating cached allocations when product eligibility changes

A cached allocation can outlive the policy that made an instrument eligible. Evaluate date-dependent eligibility before looking up the allocation. Repeat the check on the actual proposed order because direct requests can bypass the allocation function.

## Determining cache identity

For each permitted substitution, resolve the current account policy, instrument availability, effective date and fallback order. Include the resulting eligibility flags and policy version in the key alongside the signal inputs. Include any changing tradability flags that affect selection. A date-only key misses an intraday restriction, while a key based solely on weights misses every independent policy transition.

Freeze prices and signal weights. Make the preferred instrument unavailable and allow a proxy on the last day of a synthetic policy. Request 8% exposure and verify that the proxy receives 8%. Advance past the cutoff while leaving the preferred instrument unavailable. Compare a warmed evaluation with a fresh process. Both should now assign zero to the proxy and apply the declared fallback, such as leaving 8% in cash.

## Checking the submission route

Submit a direct purchase of the excluded proxy and replay a request queued before the change. Require a recorded rejection before dispatch for each prohibited addition. Check existing working orders separately because filtering new requests cannot cancel an earlier order. If the policy permits reductions, seed a position and verify that the same guard allows a legal exit without allowing a reversal.

Run this matrix in both directions across the boundary. Permanent exclusion can otherwise masquerade as a correct cache invalidation.

## Research value

2 + 2 + 1 + 1 — A valid cache entry can become an invalid trade even when prices and all signal weights remain unchanged.

## Project evidence

- [A proxy allocation across a policy cutoff](../../cases/study-product-eligibility-cache.md)

## Related techniques

- [Switching between proxies without doubling exposure](../execution/instrument-migration.md)
- [Separating directional restrictions from gross exposure limits](../execution/directional-order-guard.md)
- [Generating reversible source variants for backtest sweeps](../simulation/variant-isolation.md)
