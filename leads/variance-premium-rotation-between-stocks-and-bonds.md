# Variance premium rotation between stocks and bonds

**Lead L078**

Option-implied variance above recent realized variance may signal improved compensation for owning equity risk.

## Proposed rule

Subtract 252 times the 21-day average squared SPY return from squared VIX divided by 10,000. Standardize over 252 sessions using prior closes. On Friday above +0.5 buy equity futures against Treasury futures at matched risk. Below −0.5 own Treasury futures only. Otherwise hold cash.

## Comparison

Compare a static spread matched for equity beta and realized volatility. Size before the opening fill.

## Recorded result

The equity variance signal failed all sixteen paired control and placebo comparisons. Its standard futures implementation scored 0.125 Sharpe against 0.632 for the static spread and 0.355 for a one-year stale signal. The separate bond-volatility idea remained unverified.

## Research value

2 + 3 + 1 + 1 — A stale variance signal and a static spread both beat the active rule, providing complementary checks on timing value.

## Related leads

- [Equity variance premium in futures and funds](equity-variance-premium-in-futures-and-funds.md)

## Sources

- [Cboe historical Volatility Index (VIX) data](https://www.cboe.com/tradable_products/vix/vix-historical-data)
- [Expected Stock Returns and Variance Risk Premia](https://ideas.repec.org/a/oup/rfinst/v22y2009i11p4463-4492.html)
