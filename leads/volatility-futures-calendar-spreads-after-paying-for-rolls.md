# Volatility futures calendar spreads after paying for rolls

**Lead W005**

Relative prices across volatility maturities might offer a trade with less directional exposure than an outright short.

## Proposed rule

Offset nearer and deferred VIX futures in equal or volatility-matched amounts. Compare months one and two, two and four, and four and seven. Book changes on each held contract and explicitly close and replace expiring legs.

## Comparison

Compare static spreads, direction switches and curvature trades. Charge the entire roll at executable prices. Inspect February 2018 separately.

## Recorded result

All 24 contract-level tests failed the screen. In the fourth versus seventh month spread, gross Sharpe of 0.64 turned into −1.02 after ordinary roll costs. A separate volatility-balanced study found losses across ten spreads.

## Research value

2 + 2 + 1 + 1 — Rolling two legs eliminated the strongest apparent gain even far from the front contract.

## Related techniques

- [Keeping futures signals on identifiable contracts](../techniques/data/contract-identity.md)

## Related leads

- [Short and medium volatility futures pairing](short-and-medium-volatility-futures-pairing.md)
- [Selling volatility in an upward-sloping futures curve](selling-volatility-in-an-upward-sloping-futures-curve.md)
