# Separating inactive trading limits from signal simplification

**Lead S5952**

A complex portfolio may carry safeguards that never change an order alongside active rules that hurt performance.

## Proposed rule

Remove a 35% equity weight floor and a 15-session pullback holding limit one at a time. Then remove separate technology and 50-day gold moving-average checks and restrict pullback entries to closes in the bottom 15% of the daily range.

## Comparison

Compare orders across all funding modes before interpreting return differences. Construct synthetic paths that force the deleted floor and holding limit to bind. Compare the shorter rule bundle with a 10% closing threshold.

## Recorded result

Removing the floor or holding limit changed no orders over 2008–2024. The combined revision improved Sharpe in all twelve development cost and account combinations. This does not identify a unique contribution for each active edit.

An earlier threshold comparison found that closes in the bottom 10%, 15% or 20% of the day’s range all improved on a 30% cutoff in twelve account and cost comparisons, with the same direction in 2008–2014 at double costs. Tightening the condition to 5% reduced Sharpe by 0.004 to 0.009. That broader comparison helps distinguish a useful range of thresholds from the effect of simplifying other rules at the same time.

## Research value

2 + 3 + 2 + 1 — Order-level comparisons distinguish historically inactive constraints from changes that alter exposure and need fresh performance tests.

Reproducibility 1/2 — The table gives 2015–2024 portfolio Sharpe changes for the complete revision. No single deletion earns the full difference.

| Funding | Normal | Double | Triple |
| --- | --- | --- | --- |
| Cash | +0.017 | +0.013 | +0.021 |
| Limited margin | +0.009 | +0.010 | +0.013 |
| Margin at 1.0× | +0.017 | +0.008 | +0.011 |
| Margin at 1.4× | +0.014 | +0.014 | +0.012 |

## Related techniques

- [Counting decisions a rule actually changes](../techniques/design/intervention-counts.md)

## Related leads

- [Buying low closes inside long-term uptrends](buying-low-closes-inside-long-term-uptrends.md)
- [Simplifying defensive allocation rules](simplifying-defensive-allocation-rules.md)
