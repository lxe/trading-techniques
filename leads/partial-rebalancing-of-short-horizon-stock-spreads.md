# Partial rebalancing of short-horizon stock spreads

**Lead W022**

A stock may be cheap relative to several peers at once. Requiring agreement among historically reliable pairs could distinguish a temporary price gap from a move in just one peer. Partial rebalancing addresses the cost of trading that signal.

## Proposed rule

Form same-sector pairs among historical index constituents. Standardize each price spread relative to its own history, with positive values meaning the stock is expensive. Over the trailing 252 sessions, score each pair by its simulated mean-reversion profit before costs times the fraction of divergences beyond 1.5 standard deviations that converged within a fixed 10–20 session horizon. Only count signals whose entire evaluation window has elapsed.

Average qualifying spread scores for each stock, weighting by the pair’s convergence fraction. Require three or more peers to agree on direction. Test a separate veto for volume above 2.5 times the twenty-session average or an absolute daily move above 3.5 standard deviations. At the next open, trade 30–60 stocks, capping each at 1% of portfolio value. Compare buying the cheap stocks alone with adding shorts of expensive stocks to neutralize market exposure.

## Comparison

Fix the spread model, convergence criterion and pair selection cutoff before ranking stocks. Compare full adjustment to trading a fixed fraction of each target gap. Charge 3, 6 and 9 basis points per trade with 60 basis points of annual borrow. Measure the gross result by period before attributing the failure to costs.

## Recorded result

A first screen showed how sensitive performance was to the spread lookback. At double costs, development Sharpe ranged from −1.30 to −0.72 for twenty sessions and from −0.40 to +0.06 for sixty. In a separate period comparison the shock veto produced gross Sharpe of 0.10 in 2017–2024 against 0.17 without it.

Annual turnover of 19 to 51 times capital consumed the earlier gross edge. The later gross performance was weak even before those charges. The archived summary omits the exact partial adjustment fraction.

## Research value

2 + 2 + 1 + 1 — Separating gross deterioration from trading friction shows why reducing order size cannot fully restore an old signal.

Reproducibility 1/2 — The ranges summarize screened variants. Endpoints need not refer to the same parameter setting.

| Period | Gross Sharpe | Double-cost Sharpe |
| --- | --- | --- |
| 2009–2015 | 0.88 to 1.00 | −0.24 to 0.29 |
| 2017–2024 | 0.03 to 0.17 | −1.07 to −0.47 |

## Related techniques

- [Ranking smooth market-adjusted trends](../techniques/signals/residual-trend.md)

## Related leads

- [Weekly reversal across nine market-adjusted sectors](weekly-reversal-across-nine-market-adjusted-sectors.md)
- [Pausing paired trades after spread instability](pausing-paired-trades-after-spread-instability.md)

## Sources

- [Identifying mispricing in statistical arbitrage](https://robotwealth.com/when-is-a-mispricing-not-a-mispricing/)
- [The Metamorphosis · Robot Wealth trading research](https://robotwealth.com/the-metamorphosis/)
- [Resource requirements for a solo statistical arbitrage operation](https://robotwealth.com/resourcing-a-triangulated-stat-arb-operation-as-a-solo-trader/)
