# Reusing portfolio totals between price, quantity and leverage changes

A portfolio can answer several valuation queries during one decision. Cache signed holdings value, gross value and margin together, then invalidate the three totals whenever an input changes. The active holdings array alone cannot detect a price update to an existing position.

## Two independent counters

Use one generation counter for active membership and another for valuation inputs. Synchronize the holdings array before testing either counter. Reuse the saved totals only if the active mapping, its generation and the valuation generation still match. Otherwise traverse the current holdings once in the reference order. For a simple leverage model, accumulate signed quantity times price, its absolute value and that absolute value divided by leverage. Add current cash separately when reporting portfolio value.

Instrument direct property writes, native bar updates, bulk opening marks, closing prices, fills and leverage setters. Refresh before dispatching callbacks that can query account state. A process-wide counter is simple, though unrelated accounts updating prices can erase its benefit. Count actual recomputations per read under a representative tick load.

## Mutations without membership changes

Hold 50 shares at 100 with leverage two. Repeated queries should produce signed and gross values of 5,000 and margin of 2,500 after one scan. Raise the mark to 120, change leverage to four, then switch the signed quantity to −25. The successive margin values should be 3,000, 1,500 and 750. The final signed and gross values should differ in sign.

Change cash alone and require immediate portfolio repricing without another holdings scan. Compare against an uncached implementation after each write and include a same-size replacement of one active instrument.

## Research value

2 + 3 + 1 + 1 — Leverage changes can invalidate margin without changing either the active instruments or their marked values.

Reproducibility 1/2 — Recalculate the successive margin values in the recorded mutation test, which resets leverage to one before reversing the position.

## Project evidence

- [Independent mutations of price, leverage and signed quantity](../../cases/study-valuation-epochs.md)

## Related techniques

- [Refreshing a compact holdings array when membership changes](../performance/holdings-array-invalidation.md)
- [Running a stateful multi-session replay in one Zig call](../performance/native-account-loop.md)
- [Testing portfolio conservation independently of the execution engine](../simulation/ledger-conservation.md)
