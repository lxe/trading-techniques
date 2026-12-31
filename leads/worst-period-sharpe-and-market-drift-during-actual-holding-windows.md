# Worst-period Sharpe and market drift during actual holding windows

**Lead W087**

A positive full-period Sharpe ratio can conceal both a weak regime and ordinary market exposure concentrated in selected hours.

## Proposed rule

Partition history into 2008–2014, 2015–2021 and 2022–2024. Calculate net Sharpe on a consistent return clock within each period and report the minimum alongside the three estimates. Reserve 2025–2026 for a separate evaluation. For directional trades, measure benchmark returns over exactly the same holding intervals and estimate how much strategy return remains after accounting for those moves.

## Comparison

Compare the weakest period with the pooled result. Report active observations per period and retain a separate verdict when a period has too few trades. Compare interval-matched exposure with a full-day benchmark to identify sensitivity to the choice of clock.

## Recorded result

A subsequent portfolio review included 2025–2026 in the minimum and applied double costs to the crisis period. It reported weakest-period Sharpe ratios between 1.447 and 1.647 across four account models. The weakest period was 2008–2014. The comparison mixes a period change with a change in trading costs. The separate holding-window adjustment was proposed, with no measured result in the record.

## Research value

2 + 2 + 2 + 1 — The two checks distinguish calendar instability from returns that simply follow the underlying market during the hours held.

## Project evidence

- [The worst historical regime also used higher costs](../cases/study-regime-comparison.md)

## Related techniques

- [Ranking a proposal by its weakest account scenario](../techniques/optimization/worst-case-ranking.md)
- [Attributing returns to the preceding session’s market state](../techniques/validation/lagged-regime-attribution.md)

## Related leads

- [Opening direction as a predictor of the final trading minutes](opening-direction-as-a-predictor-of-the-final-trading-minutes.md)
- [Separate crisis exclusions before accepting an improvement](separate-crisis-exclusions-before-accepting-an-improvement.md)
- [Stability of rolling one-year Sharpe ratios](stability-of-rolling-one-year-sharpe-ratios.md)

## Sources

- [Measuring Strategy-Decay Risk: Minimum Regime Performance and the Durability of Systematic Investing](https://arxiv.org/abs/2604.08356)
- [Measuring Strategy-Decay Risk: Minimum Regime Performance and the Durability of Systematic Investing · journal edition](https://doi.org/10.3905/jpm.2025.1.807)
- [Hard to Fool: A Bounded LLM Research Loop for Quantitative Finance, and What Two Dozen Campaigns Found](https://arxiv.org/abs/2611.06607)
- [The Science and Practice of Trend-Following Systems](https://arxiv.org/abs/2607.19497)
