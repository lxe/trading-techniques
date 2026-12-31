# Equity return continuation across the first two months of a quarter

**Lead W012**

Earnings reports for the same fiscal period arrive across consecutive months. A strong first month might therefore predict a stronger second month.

## Proposed rule

At the first month-end of each calendar quarter use the sign of the completed month’s SPY return for exposure in month two. Separately test the opposite of month two’s return in the first month of the next quarter. Repeat with QQQ.

## Comparison

Compare with static holdings, inverse signals and holding bills instead of taking short exposure. Measure the underlying month-to-month correlation separately across periods.

## Recorded result

The first-to-second month correlation for SPY changed sign. At double costs the directional timing strategy produced −0.55 development Sharpe versus +0.07 with the sign reversed. The long-only timing comparison also trailed holding the fund.

## Research value

2 + 2 + 2 + 1 — The assumed forecasting relationship itself reversed across periods, independently of the trading vehicle.

Reproducibility 1/2 — The reported first-to-second month SPY correlations show the instability of the proposed relationship. Monthly observations are unavailable for uncertainty estimates.

| Sample | Correlation |
| --- | --- |
| 2008–2014 | +0.402 |
| 2015–2024 | −0.134 |

## Related techniques

- [Attributing returns to the preceding session’s market state](../techniques/validation/lagged-regime-attribution.md)

## Related leads

- [Technology and small-cap earnings-season drift](technology-and-small-cap-earnings-season-drift.md)
- [Equity exposure during the first three monthly sessions](equity-exposure-during-the-first-three-monthly-sessions.md)

## Sources

- [Earnings-Calendar Seasonality in SPY: Which Month of the Quarter to Own](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7785521)
- [Quantpedia analysis of SPY returns by month of the earnings quarter](https://quantpedia.com/earnings-calendar-seasonality-in-spy-which-month-of-the-quarter-to-own/)
