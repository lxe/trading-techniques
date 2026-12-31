# Trading one month ahead of commodity seasonality

**Lead W001B**

If traders anticipate seasonal demand, commodity returns might concentrate in the month preceding the usual buying period.

## Proposed rule

At each month-end rank commodities by their average return in the calendar month two months ahead over the preceding five to ten years. For example, rank by past March returns at the end of January and trade the ranking during February. Use liquid futures before first notice.

## Comparison

Compare with trading in the seasonal month itself. Check earlier years and smaller contract sets separately, keeping rolls and position sizing consistent.

## Recorded result

At double costs the 16-market version reached just 0.01 development Sharpe and lowered portfolio Sharpe by 0.203. None of the three universes produced positive Sharpe in the earlier window.

## Research value

2 + 2 + 2 + 1 — The one-month lead has a clear timing prediction that failed across alternative tradable universes.

Reproducibility 1/2 — The table checks the sign of each reported standalone Sharpe at double costs. Contract histories are needed to reconstruct returns.

| Contract set | Earlier | Development |
| --- | --- | --- |
| 16 markets | −0.30 | 0.01 |
| 10 markets | −0.55 | −0.15 |
| 7 smaller contracts | −0.49 | −0.07 |

## Related techniques

- [Keeping futures signals on identifiable contracts](../techniques/data/contract-identity.md)

## Related leads

- [Monthly ranking by futures return skewness](monthly-ranking-by-futures-return-skewness.md)
- [Commodity basis momentum after enforcing tradable maturities](commodity-basis-momentum-after-enforcing-tradable-maturities.md)

## Sources

- [Anticipating seasonal commodity trades](https://quantpedia.com/traders-guide-to-front-running-commodity-seasonality/)
- [Return Seasonalities](https://www.nber.org/papers/w22040)
