# Using neighboring futures markets to predict trends

**Lead W092**

A contract’s next return might follow trends in related markets that have already moved. Keeping each contract out of its own predictor makes that claim testable.

## Proposed rule

Use 16 commodity, four Treasury, six currency and four equity index futures. Form comparable volatility-scaled trend features. Estimate a sparse matrix of nonnegative similarity weights from trailing windows of 252 to 1,260 sessions. Set every diagonal entry to zero and normalize each nonempty row to sum to one. Multiply each row by the other markets’ features for the next session’s signal.

## Comparison

Compare with each contract’s own trend, a network limited to the same asset class and a reversed signal. Smooth over 5, 10 or 20 sessions. Include rolls and doubled and tripled costs. Evaluate 2011–2014 and 2015–2024 separately.

## Evidence limitation

No matched replay of the proposed network is recorded. Performance of individual-market trend rules cannot determine the value of cross-market links.

## Research value

2 + 3 + 2 + 0 — Removing self-links and then removing cross-asset links would identify which sources of information matter, even if all variants move together.

## Related techniques

- [Freezing a hypothesis before validation](../techniques/design/frozen-tests.md)

## Related leads

- [Non-equity futures trend diversification](non-equity-futures-trend-diversification.md)
- [Asymmetric sizing across four trend states](asymmetric-sizing-across-four-trend-states.md)
- [Multiple trend speeds across futures markets](multiple-trend-speeds-across-futures-markets.md)

## Sources

- [Network momentum in futures prices](https://www.quantitativo.com/p/network-momentum)
