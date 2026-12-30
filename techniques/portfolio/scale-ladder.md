# Testing account size with discrete positions

Find the balances at which a discrete order first becomes feasible. Replay the same strategy at several starting balances. At each decision use contemporaneous prices, contract multipliers and lot sizes to calculate the gross notional of a complete trade. Round the allowed gross budget divided by that notional down to whole trades. Then check fees, available collateral and pending orders before dispatch.

Suppose a spread requires one contract of each of two maturities in equal quantity. At the chosen prices their notionals are 48,000 and 49,000. A strategy targets gross notional equal to 80% of starting capital and rounds complete pairs down. At 100,000 the 80,000 budget buys no pair. At 125,000 the 100,000 budget buys one, and at 250,000 the 200,000 budget buys two. The smallest account never experiences the spread return under this policy.

Now impose a hypothetical margin requirement of 10,000 per pair and a fixed fee of four per contract per side. Check the notional limit and available margin separately, then charge 16 for a one-pair round trip. A useful boundary test runs just below and just above 121,250 of starting capital, where 80% first reaches 97,000. Inspect both order quantities together. Rounding each maturity independently can introduce a directional position near a threshold.

Report desired and realized exposure by instrument, zero-sized orders and cost as a fraction of capital. Add test points immediately on either side of the first executable contract size.

## Research value

1 + 3 + 1 + 1 — Share rounding and fee thresholds can invalidate comparisons scaled from one account size.

## Project evidence

- [Discrete contract capacity](../../cases/scale.md)
- [Mismatched daily strategy defaults](../../cases/control.md)

## Related techniques

- [Testing a new strategy in a shared account](../portfolio/marginal-contribution.md)
- [Keeping futures signals on identifiable contracts](../data/contract-identity.md)
- [Separating size impact, spread allowance and roll costs](../execution/bounded-impact.md)
- [Modeling nonlinear commissions at the order level](../execution/commission-boundaries.md)
- [Comparing arithmetic fixed-capital estimates with account replays](../validation/constant-capital-proxy.md)
- [Auditing a surrogate by replaying rejected proposals](../optimization/screen-recall.md)
