# Separating spread, slippage and borrow

Separate the cost of entering and exiting a position from the cost of carrying it. Run the same account under a sequence of explicit pricing rules and save the effective settings for each run. A useful sequence starts with no trading or holding costs.

| Stage | Change from the preceding run |
|---|---|
| Midpoint | Value each simulated execution at the contemporaneous midpoint |
| Crossing | Buy at the ask and sell at the bid |
| Slippage | Move each crossing price against the order by a specified number of basis points |
| Commissions | Apply the fee schedule to executed quantities |
| Carry | Accrue borrow on open shorts and financing on eligible debit balances |

For an illustrative simple-interest borrow model, charge absolute short shares times the designated closing mark times the annual borrow rate in decimal form times calendar days divided by 360. A $20,000 short at 9% for three nights costs $15. Record the rate date, charge interval, day-count basis and treatment of holidays. Keep borrow and debit interest separate so that a zero-slippage run can still disclose its carrying costs.

## Reconstructing a round trip

Suppose the quote stays at $49.99 bid and $50.01 ask. A 500-share round trip has zero midpoint gain and loses $10 crossing the book. Add 1 bp per side to the magnitude of the adverse adjustment, calculated before price rounding. This costs another $5 across the two legs. Two $1 commissions bring the loss to $17, or 6.8 bp of the $25,000 opening midpoint value.

Doubling only slippage and commissions produces a $24 loss. Multiplying the entire $17 by two also stresses the spread. Check the actual execution prices, fees and cash debits against the intended rule.

Use a frozen trade list to attribute direct costs. When cash, position sizing or future eligibility depends on earlier charges, rerun the strategy for each stage and report changes in accepted orders alongside the direct cost difference.

## Research value

0 + 2 + 0 + 1 — A sweep over costs reveals how close a strategy is to losing its apparent advantage.

## Project evidence

- [Opening dispersion in nine sector ETFs](../../cases/sector.md)
- [Commodity curve signal traded through funds](../../cases/carry.md)
- [Overnight shock continuation](../../cases/overnight.md)

## Related techniques

- [Testing that later prices cannot change submitted orders](../simulation/fill-perturbation.md)
- [Testing a new strategy in a shared account](../portfolio/marginal-contribution.md)
- [Separating size impact, spread allowance and roll costs](../execution/bounded-impact.md)
- [Modeling nonlinear commissions at the order level](../execution/commission-boundaries.md)
- [Batching independent fill calculations across a native boundary](../simulation/native-broker-batches.md)
- [Selecting a fill reference for normal, locked and missing quotes](../execution/quote-side-reference.md)
- [Measuring currency drift across regional trading hours](../signals/currency-session-segmentation.md)
- [Following the trend of a Treasury maturity spread](../signals/curve-spread-trend.md)
- [Scaling within-industry reversal trades by market stress](../signals/industry-liquidity-reversal.md)
- [Path dependence in opposing leveraged funds](../signals/leveraged-pair-decay.md)
- [Pausing pairs trades after a change in spread behavior](../signals/spread-change-detection.md)
- [Volatility exposure after a spike begins to subside](../signals/volatility-cooling-filter.md)
- [Entering a volatility hedge only on the first threshold crossing](../signals/volatility-rsi-cross.md)
- [Distinguishing daily crisis deductions from stressed fill costs](../validation/crisis-return-haircut.md)
