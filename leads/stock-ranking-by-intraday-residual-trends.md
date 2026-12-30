# Stock ranking by intraday residual trends

**Lead L136A**

Persistent buying during trading hours may identify stronger stocks than daily returns suggest.

## Proposed rule

Monthly, omit the five latest sessions and subtract 126-day market beta times SPY’s open-to-close log return from each stock’s corresponding return. Rank cumulative residuals by 90-day slope times regression fit. Buy twelve stocks and retain existing selections through rank twenty-four.

## Comparison

Repeat with overnight and close-to-close returns under the same eligibility and sizing rules.

## Recorded result

Ranking stocks by open-to-close residuals produced 0.927 Sharpe in 2015–2024 versus 0.666 for overnight residuals. Keeping the full close-to-close series was stronger than either at 1.208.

## Research value

2 + 2 + 1 + 1 — Intraday scores beating overnight scores still fall short of using both, an important distinction for return decomposition.

## Related leads

- [Intraday stock accumulation versus broad market effects](intraday-stock-accumulation-versus-broad-market-effects.md)
