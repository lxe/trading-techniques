# Removing size and value exposure before ranking stock trends

**Lead S5287**

Small-company and value exposure can masquerade as persistent stock-specific momentum.

## Proposed rule

Extend a market regression with the return spreads IWM minus SPY and IVE minus IVW. Rank the resulting residual trends. Test a separate long Treasury factor with TLT.

## Comparison

Keep membership and execution fixed. Remove 2020 and 2022 separately before crediting the factor adjustment.

## Recorded result

The value and three-factor rankings added 0.043 to 0.044 standalone Sharpe during 2015–2024. Without 2020 the full portfolio changes were −0.0072 and −0.0211. The extra factors failed the portfolio test.

## Research value

2 + 2 + 1 + 1 — A standalone improvement reversed after portfolio integration and removal of one year.

## Related techniques

- [Ranking smooth market-adjusted trends](../techniques/signals/residual-trend.md)

## Related leads

- [Removing additional factors from stock trends](removing-additional-factors-from-stock-trends.md)
- [Stock trends after removing equity and rate exposure](stock-trends-after-removing-equity-and-rate-exposure.md)

## Sources

- [Residual Momentum](https://pure.eur.nl/en/publications/residual-momentum/)
