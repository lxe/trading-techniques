# A third defensive choice on top of an existing dollar hedge

**Lead W106**

A positive dollar trend could offer a fallback when both gold and Treasuries decline. An existing dollar hedge changes how much extra protection that fallback can provide.

## Proposed rule

When a defensive allocation becomes available, select gold first if its trailing return is positive, then intermediate Treasuries. If neither qualifies, consider a dollar fund before bills. The proposal used roughly 64 sessions. Compare full allocation with an 8% volatility target based on twenty sessions. The recorded follow-up used a UUP trend signal with USDU exposure.

## Comparison

Keep the standing 15% dollar hedge in place. Reverse the signal, compare equal and inverse-volatility blends of qualifying assets, and test routing only residual capital to dollars. Fix the lag convention because 64 price observations span 63 daily returns.

## Recorded result

The active dollar fallback reduced development Sharpe across all four models at double costs and lost to the reverse signal. Blending the three defensive funds and redirecting residual gold capital also hurt. Replacing idle crypto funds helped earlier stress results but reduced development Sharpe.

## Research value

2 + 2 + 2 + 1 — The standing hedge already supplied dollar exposure. Explicitly testing the incremental position prevents assigning the existing hedge’s value to a second purchase.

Reproducibility 1/2 — Reported development Sharpe changes at double costs distinguish the competing allocations. The ranges combine account configurations and, where applicable, sizing variants.

| Rule | Minimum | Maximum |
| --- | --- | --- |
| Full or volatility-scaled fallback | −0.018 | −0.005 |
| Reverse trigger | +0.005 | +0.011 |
| Three-fund blend | −0.034 | −0.007 |
| Unused gold allocation | −0.036 | −0.011 |
| Unused crypto allocation | −0.020 | −0.002 |

## Related techniques

- [Defensive allocation by stock–bond correlation and yield changes](../techniques/portfolio/defensive-asset-routing.md)

## Related leads

- [Adding the dollar to a defensive rotation](adding-the-dollar-to-a-defensive-rotation.md)
- [Three defensive funds selected by 64-session returns](three-defensive-funds-selected-by-64-session-returns.md)
- [A standing dollar hedge versus timed currency carry](a-standing-dollar-hedge-versus-timed-currency-carry.md)

## Sources

- [WisdomTree Launches Bloomberg U.S. Dollar Bullish Fund (USDU)](https://www.wisdomtree.com/us/media/investments/wisdomtree-launches-bloomberg-us-dollar-bullish-fund-usdu-12-18-13-final-1533)
- Defense First: A Multi-Asset Tactical Model for Adaptive Downside Protection · `src-caf1c6340f46`
- [Tactical rotation between defensive and risk-seeking allocations](https://www.quantitativo.com/p/from-defense-to-offense-a-tactical)
