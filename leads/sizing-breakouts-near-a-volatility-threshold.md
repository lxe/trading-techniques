# Sizing breakouts near a volatility threshold

**Lead L210**

An abrupt switch from zero exposure to full size can overweight weak breakouts when volatility is low.

## Proposed rule

Keep exposure at zero below prior VIX of 13.5. From 13.5 to 18, increase the multiplier linearly from zero or 0.25 to one. Skip values at or below 0.05. Apply the multiplier to the intraday position size.

## Comparison

Vary the endpoints and invert the ramp. Check turnover and returns in 2008–14 and 2015–24 before relying on standalone results.

## Recorded result

With a zero floor, the initial screen estimated a 0.0421 increase in portfolio Sharpe at doubled costs and a 29.6% reduction in development turnover. The subsequent full-account test rejected the change.

## Research value

1 + 2 + 2 + 1 — The smooth ramp cuts turnover in screening but fails the later account test.

## Project evidence

- [Reconciling renamed hypotheses across independent research logs](../cases/study-hypothesis-identity.md)

## Related techniques

- [Reconciling renamed hypotheses across independent research logs](../techniques/design/hypothesis-identity.md)

## Related leads

- [Confirming a Nasdaq trade with the broad market](confirming-a-nasdaq-trade-with-the-broad-market.md)
- [Buying brief pullbacks in rising funds](buying-brief-pullbacks-in-rising-funds.md)
- [Full-account test of volatility threshold smoothing](full-account-test-of-volatility-threshold-smoothing.md)
