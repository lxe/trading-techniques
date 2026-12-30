# A cash reserve for simultaneous fund allocations

**Lead S1379**

A small portfolio allocation can still exhaust available cash when its internal gross exposure expands.

## Proposed rule

Cap standalone gross of a 20%-weighted fund allocation at 1.5 times its own capital. That limits its contribution to 30% of total equity. Combined with another 50% long allocation, risky holdings reach 80% against an 85% ceiling.

## Comparison

Compare uncapped targets and count cash-reserve breaches, overnight borrowing and minimum free margin.

## Recorded result

Uncapped targets breached the 85% risky-long ceiling on 18 days at one sizing setting and 51 days at a higher one. Capping the 20%-weighted strategy at 1.5 times its own capital kept the combined maximum at 80%, with no breaches in the test.

## Research value

1 + 2 + 0 + 1 — Translating a sleeve cap into total equity removes observed reserve breaches with simple arithmetic.

## Related techniques

- [Computing funding trims on planned positions](../techniques/execution/projected-holdings.md)

## Related leads

- [Whole-contract feasibility during overlapping strategies](whole-contract-feasibility-during-overlapping-strategies.md)
- [Adding calendar strategies without displacing the core](adding-calendar-strategies-without-displacing-the-core.md)
