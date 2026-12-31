# Bitcoin weekend direction and Monday returns

**Lead S4860**

Trading outside exchange hours might predict the direction of Monday demand.

## Proposed rule

Measure the Friday-to-Sunday Bitcoin move and follow its sign only on Monday. Separate longs after rising weekends from shorts after falling weekends. Distinguish continuous-market returns from those accessible after the 09:30 Eastern equity open.

## Comparison

Compare unconditional Monday longs and check whether the main trend portfolio already holds the same exposure.

## Recorded result

Across 470 weeks, following Bitcoin’s weekend move on Monday produced Sharpe of 0.629 versus 0.880 for unconditional Monday longs. Shorting after down weekends yielded −0.143.

## Research value

1 + 2 + 1 + 1 — Unconditional Monday longs beat the weekend predictor, especially its losing short leg.

Reproducibility 1/2 — The 470-week screen separated unconditional Monday exposure from a weekend-direction rule. The short leg overlaps the direction rule and cannot be counted as an independent trial.

| Monday exposure | Reported Sharpe |
|---|---|
| Long every week | 0.880 |
| Follow weekend direction | 0.629 |
| Follow weekend direction, double costs | 0.523 |
| Short after negative weekend | −0.143 |

## Related techniques

- [Separating a signal from passive exposure](../techniques/design/matched-controls.md)

## Related leads

- [Weekend Bitcoin returns as a Monday equity signal](weekend-bitcoin-returns-as-a-monday-equity-signal.md)
- [Bitcoin returns inside and outside US fund trading hours](bitcoin-returns-inside-and-outside-us-fund-trading-hours.md)

## Sources

- [A crypto-stock weekend effect: Predicting Monday stock returns using weekend cryptocurrency returns](https://doi.org/10.1016/j.frl.2025.108661)
