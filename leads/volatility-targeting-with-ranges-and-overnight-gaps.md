# Volatility targeting with ranges and overnight gaps

**Lead W088**

A daily high and low summarize intraday movements, but an instrument can open far from the previous close and barely move afterward. A range-only sizing rule can increase exposure after this kind of shock.

## Proposed rule

Over 20 sessions compare close-to-close volatility with the Parkinson high–low estimator and with Yang–Zhang volatility. For the latter, add overnight log-return variance to a weighted average of open-to-close variance and the Rogers–Satchell range estimate. Use weight 0.34 divided by (1.34 + 21/19) for open-to-close variance. Trade only after the bar completes.

## Comparison

Compare a full replacement and a half blend with the original estimate. Test the equity allocation alone before replacing all strategies. Check average exposure and isolate the 2008–2014 stress sample.

## Recorded result

Equity sizing by high–low range alone cut development Sharpe by 0.068 to 0.116 and deepened drawdown by 77 to 258 basis points. Adding the overnight component reduced the damage but failed to beat the original rule at double costs in any of four configurations.

## Research value

2 + 3 + 2 + 1 — The overnight correction addresses a real measurement omission. A separate comparison still favors the simpler estimator for portfolio sizing.

Reproducibility 1/2 — These are the reported bounds on changes in development Sharpe at double costs across account configurations. The intervals establish direction without reconstructing volatility histories or positions.

| Replacement | Lowest change | Highest change |
| --- | --- | --- |
| Equity Yang–Zhang | −0.015 | −0.010 |
| Half blend on equities | −0.008 | −0.003 |
| Yang–Zhang across strategies | −0.049 | −0.041 |
| Crypto Rogers–Satchell | −0.039 | −0.015 |

## Related techniques

- [Standardizing an overnight move for a cash-open test](../techniques/signals/overnight-shock.md)

## Related leads

- [Scaling crypto exposure continuously with trend strength](scaling-crypto-exposure-continuously-with-trend-strength.md)
- [Volatility control using feedback from managed returns](volatility-control-using-feedback-from-managed-returns.md)
- [Downside-only crypto volatility sizing](downside-only-crypto-volatility-sizing.md)

## Sources

- Yang–Zhang estimation of volatility from open, high, low and closing prices · `src-fd2bd478f512`
- Garman–Klass estimation of volatility from open, high, low and closing prices · `src-f44ec286aeb3`
