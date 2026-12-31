# Annual equity dividend futures during a cancellation shock

**Lead W020**

Annual dividend futures may trade below subsequently paid dividends, but a sudden change in expected payouts can affect several annual contracts at once.

## Proposed rule

Compare long positions in the nearest three annual S&P 500 dividend contracts. Hedge the equity sensitivity with SPY, or pair a deferred contract against the front year. Separately require favorable carry and price trend.

## Comparison

Keep March 2020 in the sample and measure how much a broad equity hedge and an adjacent-year spread reduce the loss. Compare each implementation with the same portfolio without dividend futures.

## Recorded result

The 2015–2024 test recorded standalone drawdowns of 36.5% to 47.4% around dividend cancellations. All eleven variants increased portfolio drawdown. Even adding the carry and trend conditions deepened it by 481 basis points.

## Research value

2 + 3 + 2 + 1 — Equity beta and differences between annual maturities did not remove the common payout shock. The drawdown comparison mattered more than small positive excess Sharpe ratios.

Reproducibility 1/2 — These are reported increases in maximum portfolio drawdown in basis points. The lower endpoints check whether any construction avoided worsening the drawdown.

| Construction | Smallest increase | Largest increase |
| --- | --- | --- |
| Static | 773 | 1130 |
| SPY hedge | 968 | 1358 |
| Calendar spread | 782 | 940 |
| Carry with trend | 481 | 481 |

## Related techniques

- [Distinguishing daily crisis deductions from stressed fill costs](../techniques/validation/crisis-return-haircut.md)

## Related leads

- [Predicting dividend months from quarterly schedules](predicting-dividend-months-from-quarterly-schedules.md)
- [Monetizing deep downside puts against an already defensive portfolio](monetizing-deep-downside-puts-against-an-already-defensive-portfolio.md)

## Sources

- Valuation of dividend claims in the 2012 van Binsbergen, Brandt and Koijen study · `src-ba26a2aa1fa1`
