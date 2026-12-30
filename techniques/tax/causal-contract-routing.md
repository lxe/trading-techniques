# Choosing a contract at entry with lagged funding data

A backtest comparing direct exposure with a futures substitute needs a dated availability table and a routing rule known before each entry. Store the selected instrument on the lot. Later changes to funding must leave that opening decision intact.

## Constructing a funding proxy

For each underlying, sum the fractional funding observations in each completed UTC day. Multiply by 365 and 10,000 to obtain annualized basis points. A trailing 20-day mean ending on the previous day is one proxy for contract cost. Require a declared minimum number of real observations and check publication times. Perpetual funding and the spread on a dated future can differ.

Suppose the scenario allows a contract only after launch and when that proxy is at most 750 basis points. An observation of 400 admits an entry and 1,200 blocks it. Before launch or during insufficient history, use the configured alternative. Avoid backfilling a missing initial mean with a later value. Recompute the series on progressively longer prefixes and verify that earlier choices never change.

## Reconciling daily cost with the lot

For a synthetic annual carry of 4%, collateral credit of 1.8% and roll cost of 0.1%, a 10% portfolio exposure incurs `0.10 × (0.04 − 0.018 + 0.001) / 252` per modeled trading day, about 0.091 basis points. Zero exposure must cost zero. State whether a negative net basis is floored.

Force funding above the threshold halfway through a holding. An entry-only policy should still charge the held contract. A daily switching policy needs explicit closing and opening trades, including costs and realized results. Comparing daily charges with the held lots catches a mixture of those policies.

## Research value

2 + 3 + 1 + 1 — An unavailable contract or a funding estimate filled from later days can give a simulated route an impossible advantage.

## Project evidence

- [Launch gating and a warmup ambiguity in funding estimates](../../cases/study-causal-contract-routing.md)

## Related techniques

- [Charging both sides of a futures roll and removing displaced borrow](../tax/futures-carry-bridge.md)
- [Assigning tax rules to the instrument actually held](../tax/wrapper-tax-policy.md)
- [Keeping futures signals on identifiable contracts](../data/contract-identity.md)
