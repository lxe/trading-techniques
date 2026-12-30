# Cross-sectional momentum with perpetual funding

A perpetual futures momentum strategy trades relative price strength while paying or receiving periodic funding. Each contract has its own settlement schedule. A credible replay needs the marked position immediately before every transfer, including transfers between rebalances.

## Illustrative ranking schedule

Define days in UTC. At the start of day T each Monday, rank contracts by the close of day T−2 divided by the close of T−22, minus one. This leaves day T−1 out of the return. Require a point-in-time listing record, positive marks and twenty daily returns through T−2. Use a consistent quote currency and linear contract type.

One example takes the top and bottom thirds by count, rounding each down and breaking ties by contract ID. Allocate 50% gross to each side in proportion to inverse sample volatility over those twenty days. Exclude zero-volatility contracts before ranking. Submit at the first executable quotes after the decision. Mark the resulting quantities as prices change, with no interim rebalancing.

## Signed settlement example

Imagine two perpetual contracts with lagged endpoint prices of 100 and 110 for the first, and 100 and 95 for the second, ordered from older to newer. Their momentum scores are +10% and −5%. Suppose the resulting positions at a funding event are long 12,000 of the first and short 8,000 of the second. Use the convention that positive rates transfer cash from longs to shorts.

If the first rate is +0.02%, the long pays 2.40. If the second rate is −0.01%, the short pays 0.80. Total financing is a 3.20 debit even though the positions have opposite signs. In a replay, calculate each transfer as minus signed marked notional times its own rate. Move the short entry from one minute before settlement to one minute afterward and confirm that the second debit disappears. Keep the price-return ledger unchanged in this fixture so the test isolates funding eligibility.

For a linear contract, signed notional is the signed number of contracts times the contract multiplier times the settlement mark. Store the rate as a decimal for that settlement interval. Follow the venue’s event ordering if an execution and funding share a timestamp.

Using present-day survivors omits delisted assets. Subtracting a uniform financing rate can misstate both the direction and amount of funding. Spot returns do not reproduce perpetual cash flows.

Separate price return, funding and turnover. Compare a funding-only ranker, a delayed ranker and omitted-asset variants. Stress delistings and retest weekly start days without selecting the strongest one.

## Research value

2 + 2 + 1 + 1 — The return attributed to selection depends on which existing exposure funds it.

## Project evidence

- [Cross-sectional perpetual futures momentum](../../cases/crypto.md)

## Related techniques

- [Removing assets and shifting rebalance days](../validation/universe-ablations.md)
- [Separating spread, slippage and borrow](../execution/cost-ladder.md)
