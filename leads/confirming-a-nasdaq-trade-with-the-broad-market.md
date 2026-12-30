# Confirming a Nasdaq trade with the broad market

**Lead L210B**

Index-wide participation may distinguish a persistent breakout from an isolated Nasdaq move.

## Proposed rule

At the proposed trade time, subtract SPY’s opening price from its current price. Multiply by the proposed trade direction, with +1 for long and −1 for short. Allow a new entry only when the product is positive.

## Comparison

Invert confirmation and test the rule with and without volatility scaling. Compare stressed execution costs across historical periods.

## Recorded result

The SPY confirmation rule initially added 0.0079 to portfolio Sharpe at doubled costs. The later full-account comparison rejected it alongside the smooth volatility ramp.

## Research value

1 + 2 + 1 + 1 — A precisely timed second-index confirmation fails to retain its isolated gain after full replay.

## Project evidence

- [Reconciling renamed hypotheses across independent research logs](../cases/study-hypothesis-identity.md)

## Related techniques

- [Reconciling renamed hypotheses across independent research logs](../techniques/design/hypothesis-identity.md)

## Related leads

- [Sizing breakouts near a volatility threshold](sizing-breakouts-near-a-volatility-threshold.md)
- [Confirming Nasdaq direction with the broad market](confirming-nasdaq-direction-with-the-broad-market.md)
