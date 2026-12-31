# Volatility-premium filter for hedged index options

**Lead L039**

Option premiums may exceed realized volatility outside acute stress, but hedging and execution can absorb the difference.

## Proposed rule

After monthly expiration require prior VIX above 20-day realized volatility by two points and VIX/VIX3M below 0.98. Sell a 30–45 day SPY strangle at 15 delta per side. Check hedges at 15:45 Eastern. Exit at half the credit earned, seven days remaining or a 2.5-credit stop.

## Comparison

Compare a 20-delta put and require actual bid/ask quotes before archive truncation.

## Recorded result

Quotes stopped near expiration. Requiring real exit quotes with at least eight days remaining gave 0.13–0.24 Sharpe for strangles and 0.23–0.29 for hedged puts during 2008–2025. Both struggled in 2024–2025.

## Research value

2 + 3 + 2 + 1 — The archive stopped quoting near expiry, forcing an earlier exit rule that changed which options strategies could be tested.

## Sources

- [Trends Everywhere](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3386035)
- [The risk reversal premium](https://macrosynergy.com/research/the-risk-reversal-premium/)
