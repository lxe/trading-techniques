# Crypto momentum after perpetual funding

**Lead L105**

Relative strength among coins may persist after financing and trading costs.

## Proposed rule

Rank ten contracts by close two days ago divided by close 22 days ago minus one. Buy three winners and short three losers with equal side budgets and inverse 30-day volatility weights. Charge each eight-hour funding transfer. Test weekly and fortnightly rebalancing and a penalty for high seven-day funding.

## Comparison

Compare funding alone, equal long weights, reversed ranks and a 365-day delay.

## Recorded result

Weekly ranking of ten perpetual contracts with observed funding and 10 basis points per trade earned 1.409 Sharpe in 2021–2024 but −0.511 in January 2025 through November 2026. The later result remained negative without slippage and for all seven weekly rebalance days.

## Research value

1 + 3 + 2 + 1 — A later collapse across every rebalance weekday overturns the apparent consistency of a funding-adjusted ranking.

## Project evidence

- [Cross-sectional perpetual futures momentum](../cases/crypto.md)

## Related techniques

- [Freezing a hypothesis before validation](../techniques/design/frozen-tests.md)
- [Testing direction with inverted and delayed signals](../techniques/design/inverted-controls.md)
- [Separating a signal from passive exposure](../techniques/design/matched-controls.md)
- [Tracking reused data and sign reversals](../techniques/design/selection-history.md)
- [Cross-sectional momentum with perpetual funding](../techniques/signals/funded-momentum.md)
- [Removing assets and shifting rebalance days](../techniques/validation/universe-ablations.md)

## Related leads

- [Crypto crowding from perpetual funding rates](crypto-crowding-from-perpetual-funding-rates.md)

## Sources

- [Common Risk Factors in Cryptocurrency](https://ideas.repec.org/a/bla/jfinan/v77y2022i2p1133-1177.html)
- [Common Risk Factors in Cryptocurrency](https://www.nber.org/papers/w25882)
