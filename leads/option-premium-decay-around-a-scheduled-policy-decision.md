# Option premium decay around a scheduled policy decision

**Lead W016**

The time remaining before a scheduled announcement may matter more for same-day option prices than ordinary clock time. A drop in quoted premium after the release does not by itself measure what a trader could earn.

## Proposed rule

The proposal compares same-day index option premiums just before a 14:00 Eastern policy announcement and fifteen minutes afterward. For a risk-limited trade, specify both the sold options and the protective wings before entry. Use executable bid and ask prices at each timestamp.

## Comparison

Match ordinary days on time to expiry and entry volatility. Separate the intraday question from a trade beginning the previous close, which also takes overnight risk. Keep directional fund trades separate from option returns.

## Recorded result

A related SPY comparison sold an at-the-money call and put and bought protective options 2% away, entering the prior close and exiting at the meeting close. It lost at both cost levels. Intraday directional tests in SPY, QQQ and TLT also had negative Sharpe at double costs. Neither test isolates the proposed same-day index option window.

## Research value

2 + 2 + 2 + 1 — The original observation, the overnight option position and the intraday underlying trades have different payoff and exposure clocks.

Reproducibility 1/2 — These recorded figures describe only the prior-close SPY option trade. The table shows the sensitivity to costs without reconstructing the option quotes.

| Cost | Win rate | Basis points per event | Annualized Sharpe |
| --- | --- | --- | --- |
| Ordinary | 48.1% | −5.3 | −0.56 |
| Double | 40.5% | −8.4 | −0.82 |

## Related techniques

- [Selecting a fill reference for normal, locked and missing quotes](../techniques/execution/quote-side-reference.md)

## Related leads

- [Volatility-premium filter for hedged index options](volatility-premium-filter-for-hedged-index-options.md)
- [Intraday breakouts after scheduled macroeconomic releases](intraday-breakouts-after-scheduled-macroeconomic-releases.md)

## Sources

- [Intraday option premium decay on Federal Reserve decision days](https://www.reddit.com/r/options/comments/1v9v7h7/)
