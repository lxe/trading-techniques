# Measuring dependence on a single crisis

Measure how much of a candidate’s advantage over a fixed baseline comes from one episode. Separate the additive contribution of each period from the change in a nonlinear statistic such as Sharpe or maximum drawdown.

## Attribute relative growth

Align net fractional returns on the same calendar. Keep valid zero-return days, flag missing values and stop log attribution if either account loses all its wealth. For each session calculate

```text
relative log growth = log(1 + candidate return) − log(1 + baseline return)
```

Sum this quantity within months, calendar years and prespecified event windows. Multiply by 10,000 to express the sums in log basis points. Group related sessions into the same event. Overlapping windows can be tested separately, but their contributions cannot be added without accounting for shared dates.

For example, the largest two months contribute +90 and +30 log basis points while the rest contribute −20. Together they explain 120% of the net +100. Report signed amounts even when reporting shares. Suppress the ratio if the total is negative or close to zero under a declared tolerance.

## Exclude each episode in turn

Remove exactly the same dates from candidate, baseline and benchmark. Recompute the frozen score on the remaining observations, stating that the retained returns are concatenated for path statistics. Report the full result and every exclusion with retained session counts. Treat exclusions chosen by inspecting the best months as descriptive sensitivities. Count positive, flat and negative periods separately.

The strategy still entered later sessions with positions shaped by the deleted event. Testing a world without that shock would require reconstructing prices and rerunning the strategy. For an insurance component, compare loss reduction during other stresses and carrying costs between stresses before interpreting concentration as a defect.

## Research value

1 + 2 + 1 + 1 — Attribution by event can reveal that many profitable days represent one economic bet.

## Project evidence

- [Volatility carry during correlation stress](../../cases/crisis.md)
- [Tail risk overlay with conflicting objectives](../../cases/insurance.md)
- [Options expiration drift](../../cases/calendar.md)

## Related techniques

- [Joint block sampling for portfolio stress](../validation/joint-paths.md)
- [Scoring insurance separately from growth](../validation/risk-objective.md)
- [Comparing trailing exits with fixed payoff targets on channel breaks](../signals/channel-chandelier.md)
- [Ranking futures by trailing return skewness](../signals/futures-tail-asymmetry.md)
- [Volatility exposure after a spike begins to subside](../signals/volatility-cooling-filter.md)
- [Entering a volatility hedge only on the first threshold crossing](../signals/volatility-rsi-cross.md)
- [Ranking and neutralizing each component’s best days](../validation/best-day-deletion.md)
- [Measuring simultaneous intraday losses across open positions](../validation/synchronized-adverse-excursion.md)
