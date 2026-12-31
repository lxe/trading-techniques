# Separating the timing and magnitude of daily stock returns

**Lead W059**

Within a monthly return, recent losses may reverse while earlier gains persist. The largest daily jumps may contribute different information.

## Proposed rule

At each monthly or biweekly decision, calculate three returns in the same units. Let R5 be the most recent five-session return, R6–21 the return over the preceding sixteen sessions and M5 the average of the five largest daily returns in those 21 sessions. Rank by −R5 + 0.5 × R6–21 − 0.5 × M5. Buy 30 leaders and hedge with index futures.

## Comparison

Compare each component alone, a one-session delay and an inverse-fund hedge. Record annual turnover and the cost of changing the leaders. A separate proposal uses ridge regression on all 21 daily lags. Fit it on an expanding sample of completed outcomes. The reported combined score does not establish a separate result for that model.

## Recorded result

All ten variants lost in 2017–2024. The combined rule scored −0.15 Sharpe, deteriorating to −0.29 with another day of delay. Annual turnover of 18 to 23 times cost 134 to 211 basis points.

## Research value

1 + 2 + 1 + 1 — The effect was sensitive to realistic delay and rapid replacement of the stock list.

## Related techniques

- [Momentum measured over the older half of the year](../techniques/signals/intermediate-momentum-window.md)

## Related leads

- [Separating overnight and daytime residual trends](separating-overnight-and-daytime-residual-trends.md)
- [Stock ranking by intraday residual trends](stock-ranking-by-intraday-residual-trends.md)

## Sources

- [Daily stock returns and their impact on future stock performance](https://alphaarchitect.com/daily-stock-returns/)
