# Measuring the funding cost of transferring a hedged strategy

A long basket paired with a short index can cost more to finance when it moves to another market, even if the new hedge tracks the basket just as closely. Check which existing long position the hedge actually offsets in the combined account.

## Replay the funding decisions

Suppose an account owns 30 units of a broad index fund. A new strategy buys 20 units of stocks and requests a short exposure of 20 to that same index. If the implementation sells 20 units of the existing fund, the proceeds can finance the basket once available. Replacing the hedge with a short contract on a different index leaves the original fund invested. The basket now needs another funding source, and the futures position may tie up collateral.

Freeze the stock decisions. Run the proposed hedge against the actual book and against a cash-funded control. Retain daily purchase debits, sale proceeds available for reuse, interest paid, collateral, interest credited and hedge carry. Compute funding differences on identical dates and express them both per unit financed and per unit of account equity. A two-point annual spread on a constant 20% financed share costs about 40 basis points of account equity before compounding.

Verify that the implementation actually reduces an existing long. A correlated long held in a different account does not produce sale proceeds. If the hedge return already includes financing, adding a second carry credit inflates the comparison.

## Research value

3 + 3 + 2 + 1 — Moving to an independent universe can remove a source of funding hidden inside the original hedge.

## Project evidence

- [A mid-cap extension lost the original portfolio’s financing offset](../../cases/study-hedge-funding-transfer.md)

## Related techniques

- [Combining opposite index targets before routing the hedge](../portfolio/opposite-proxy-netting.md)
- [Isolating the value of liquid reserves](../portfolio/cash-funding.md)
- [Comparing fixed borrowing with actual daily funding needs](../tax/financing-utilization.md)
