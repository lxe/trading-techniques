# Reusing instrument objects in high-frequency lookups

Reuse one immutable object per instrument across subscriptions, callbacks and portfolio lookups. Normalize identity once at subscription, then pass the object itself through the event loop. Keep mutable marks, positions and subscription state in separate tables keyed by the instrument.

Build an identity tuple from the fields that distinguish instruments in the data model. A futures contract may require venue, root and expiry. Options also require strike and right. If a provider supplies a stable instrument ID, include its namespace and preserve any mapping between aliases and effective dates.

## Registry and equality rules

Look up the tuple in a registry and construct an object only on a miss. Cache its hash from the same tuple. Equality can first check object identity, then compare the complete tuple for objects reconstructed in another process. Resolve raw strings at the interface. Allowing a symbol to compare equal to a string with a different hash breaks dictionary membership.

Suppose 20 instruments each undergo six lookups across 390 minute callbacks. That is 46,800 lookups per session. A registry can hold 20 canonical objects for this universe. Bound its lifetime to the market store or replay so expired contracts do not accumulate indefinitely.

Test aliases, repeated subscriptions, a shared ticker on separate venues and two expiries. For every equal pair verify equal hashes and dictionary retrieval. For distinct contracts place different quantities in the ledger and verify separation after serialization. Measure actual allocation counts and elapsed lookup time while requiring unchanged orders and holdings.

## Research value

1 + 2 + 0 + 0 — Reusing instrument objects is a routine optimization. Check whether the cache and equality tests agree on market identity.

## Project evidence

- [Reusing instrument objects in high-frequency lookups](../../cases/study-symbol-interning.md)

## Related techniques

- [Tracking independent strategies in a netted account](../execution/symbol-ownership.md)
- [Checking accelerated simulation against a reference](../simulation/differential-replay.md)
