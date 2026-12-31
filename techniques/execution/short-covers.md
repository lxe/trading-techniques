# Separating a short cover from a new long position

A buy against a short position reduces gross exposure until the position reaches zero. Split a reversal there so a gross limit can block the new long without trapping the short.

Start with confirmed holdings `H < 0`. Reconcile pending orders and cancel conflicting instructions. Let `B` be the unfilled shares on confirmed working covers and `T` the desired signed position. For an intended reduction or reversal, compute

```text
cover_needed = max(0, min(T, 0) − H)
additional_cover = max(0, cover_needed − B)
```

If `B` exceeds the desired cover, request an amendment or cancellation and reconcile before adding an opposing order. An ambiguous submission remains reserved. Check the closing leg against tradability, price and applicable cash constraints. Apply the ordinary opening limits to any subsequent long purchase.

## A reversal with two working covers

Suppose `H = −80`, `B = 35` and `T = +20`. An additional 45-share purchase completes the planned cover. Hold the 20-share opening request until the account is confirmed flat and the cover orders are terminal.

If the original 35-share cover is rejected while the new 45 remains working, the short is still 80 and a replacement cover of 35 is needed. If instead the first order fills ten shares and leaves 25 working, holdings become −70 with 70 working across the two orders. Another cover would overbuy.

Test a target of −30 on the original −80 position as well. With 35 working, only 15 more are needed. Run the same cases above the gross limit. A protective reduction should proceed or identify its actual blocking constraint, while the opening leg must independently qualify.

## Releasing a hedge after confirmed sales

An order to sell stock can remain pending after the strategy has decided to reduce its hedge. If the hedge protects the remaining stock position, base the cover on confirmed reductions. For example, a proportional rule might release 40 shares of a short hedge once 100 shares of stock have sold. A fill of 25 stock shares releases only 10 hedge shares. With six already covered and two still pending, at most two more can be ordered.

Replay a rejected stock sale, a duplicate fill notification and a delayed holdings snapshot. Reconcile cumulative fills by order before releasing more of the hedge. A separate emergency limit on the short position can still require immediate action under its own rule.

## Research value

1 + 2 + 0 + 1 — A sign or quantity error during a cover can open a position in the opposite direction.

Reproducibility 2/2 — Run `python3 examples/execution/benchmark.py demo` and inspect `reversal`. It compares a defect and its repair on synthetic events.

## Project evidence

- [Net positions and risk-reducing orders](../../cases/orders.md)

## Related techniques

- [Computing funding trims on planned positions](../execution/projected-holdings.md)
- [Giving protective reductions priority over turnover rules](../execution/risk-cuts.md)
