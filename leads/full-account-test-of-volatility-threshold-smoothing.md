# Full-account test of volatility threshold smoothing

**Lead L215**

A smoother volatility gate can change cash competition and position size enough to overturn an isolated signal result.

## Proposed rule

Start the prior-VIX ramp at 13.5 and compare full-size endpoints of 17, 18 and 19 with starting multipliers of zero or 0.25. Replay the whole account, including a variant requiring SPY to confirm entry direction.

## Comparison

Use the reversed ramp as a control in the crisis window. The complete replay found weaker results and deeper drawdown in some configurations.

## Recorded result

Across 180 complete simulations, the smoothing and confirmation changes increased drawdown by 30–50 bp at 1.4 times exposure. In the crisis window the ramp produced Sharpe of 1.48–1.54 versus 1.57–1.58 for its inverse.

## Research value

2 + 3 + 2 + 1 — The full exposure and crisis comparisons reverse the earlier ranking of the volatility ramp.

## Project evidence

- [Reconciling renamed hypotheses across independent research logs](../cases/study-hypothesis-identity.md)

## Related techniques

- [Reconciling renamed hypotheses across independent research logs](../techniques/design/hypothesis-identity.md)

## Related leads

- [Confirming Nasdaq direction with the broad market](confirming-nasdaq-direction-with-the-broad-market.md)
- [Sizing breakouts near a volatility threshold](sizing-breakouts-near-a-volatility-threshold.md)
