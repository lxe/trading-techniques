# A floor on the positive-day consistency multiplier

**Lead L173C**

A lower bound may prevent abrupt changes in stock ranks when approximately half the market-adjusted returns are positive.

## Proposed rule

At monthly selection let p be the fraction of ninety daily stock returns above their market-predicted values. Multiply a positive residual trend score by the larger of 0.05 and twice p minus one.

## Comparison

Remove the 0.05 floor while keeping a zero minimum and check the isolated stock basket for unstable drawdown or Sharpe.

## Recorded result

Lowering the floor on twice the positive-day fraction minus one from 0.05 to zero cut 2015–2024 stock Sharpe from 1.363 to 1.271. The screened variant also deepened stock drawdown from 11.44% to 12.57%.

## Research value

2 + 3 + 1 + 1 — Removing a small score floor exposes an abrupt dependence on how negative consistency values are clipped.

## Related leads

- [Frequency of positive market-adjusted days](frequency-of-positive-market-adjusted-days.md)
