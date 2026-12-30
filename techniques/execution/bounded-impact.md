# Separating size impact, spread allowance and roll costs

To model adverse execution prices, express each adjustment in basis points of a common reference and keep the spread, size penalty, fixed slippage and roll allowance separate. Use either a midpoint plus an explicit half-spread or an executable bid or ask that already includes crossing the spread.

For a midpoint model, let `P` be the midpoint, `q` the signed quantity and `M` the contract multiplier. An illustrative penalty uses these terms.

```text
N         = abs(q) × P × M
impact_bp = min(cap_bp, k_bp × sqrt(N / reference_notional))
spread_bp = 5,000 × (ask − bid) / P
total_bp  = spread_bp + impact_bp + fixed_bp + roll_bp
fill      = P × (1 + sign(q) × total_bp / 10,000)
```

Use the same currency for both notionals. Reject invalid quotes or apply a separately recorded fallback. Charge the roll allowance only on eligible legs. If calibrated per round trip, allocate it across the legs once. Apply the venue’s tick rule after summing adjustments and save the unrounded result.

## Checking the price and cash effects

Suppose the reference notional is $10 million and `k` is 0.5 bp. A $2.5 million order contributes 0.25 bp before any cap. At a midpoint of $100, a 1 bp half-spread and 0.5 bp of fixed slippage produce an unrounded buy of $100.0175 and a sale of $99.9825. Either costs $437.50 relative to midpoint for 25,000 shares before commissions.

Quadrupling notional should double the uncapped size term. Test just below and above the cap, then change quantity and multiplier while preserving notional. Record the fraction of capped orders. A flat response for large trades may come entirely from the imposed ceiling.

## Research value

1 + 2 + 0 + 0 — A trade larger than available liquidity needs an explicit residual and cost rule.

## Project evidence

- [Separating size impact, spread allowance and roll costs](../../cases/study-bounded-impact.md)

## Related techniques

- [Separating spread, slippage and borrow](../execution/cost-ladder.md)
- [Testing account size with discrete positions](../portfolio/scale-ladder.md)
