# Using neighboring futures markets to predict trends

**Lead W092**

A contract’s next return might follow trends in related markets that have already moved. Keeping each contract out of its own predictor makes that claim testable.

## Proposed rule

Use 16 commodity, four Treasury, six currency and four equity index futures. Form comparable volatility-scaled trend features. Estimate a sparse matrix of nonnegative similarity weights from trailing windows of 252 to 1,260 sessions. Set every diagonal entry to zero and normalize each nonempty row to sum to one. Multiply each row by the other markets’ features for the next session’s signal.

## Comparison

Compare with each contract’s own trend, a network limited to the same asset class and a reversed signal. Smooth over 5, 10 or 20 sessions. Include rolls and doubled and tripled costs. Evaluate 2011–2014 and 2015–2024 separately.

## Recorded result

A related test used 16 commodity, five rate, six currency and three equity index futures. It estimated neighbors from trailing correlations and included both signed and positive-only weights. The signed network scored 0.035 Sharpe in 2015–2024 against −0.181 for individual-market trends and −0.577 for the inverse. All nine network variants were negative in the earlier period. Their 0.89–0.93 correlation with individual trends left little diversification.

## Research value

2 + 3 + 2 + 1 — The neighboring markets largely reproduced the individual trends. The early-period losses limit what the later comparison can establish.

## Related techniques

- [Freezing a hypothesis before validation](../techniques/design/frozen-tests.md)

## Related leads

- [Non-equity futures trend diversification](non-equity-futures-trend-diversification.md)
- [Asymmetric sizing across four trend states](asymmetric-sizing-across-four-trend-states.md)
- [Multiple trend speeds across futures markets](multiple-trend-speeds-across-futures-markets.md)

## Sources

- [Network momentum in futures prices](https://www.quantitativo.com/p/network-momentum)
- Network Momentum Across Asset Classes · `src-169a63802051`
