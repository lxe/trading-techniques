# Checking a Treasury overnight short after reversing costs

**Lead S4872**

A losing long strategy can appear to imply a profitable short when transaction costs explain most of its losses.

## Proposed rule

Use overnight TLT results at normal and doubled costs to estimate the contribution of friction. Reconstruct the gross directional return, reverse only that component and deduct execution and borrowing expenses again.

## Comparison

Compare the reconstructed short with a direct replay. Simply changing the sign of a net return incorrectly converts fees into income.

## Recorded result

Overnight TLT longs had Sharpe of −0.979 at normal costs and −1.682 at doubled costs. The estimated gross short Sharpe was only 0.276 and dropped to about −0.53 after costs and borrow.

## Research value

2 + 3 + 0 + 1 — Reversing only gross returns prevents treating the losing long strategy’s costs as short-side income.

## Related techniques

- [Separating spread, slippage and borrow](../techniques/execution/cost-ladder.md)
- [Testing direction with inverted and delayed signals](../techniques/design/inverted-controls.md)

## Related leads

- [Overnight reversal after daytime liquidation](overnight-reversal-after-daytime-liquidation.md)
