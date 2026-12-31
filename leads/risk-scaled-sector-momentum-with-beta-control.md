# Risk-scaled sector momentum with beta control

**Lead L100**

Reducing momentum exposure during volatile periods may limit reversal losses independently of market hedging.

## Proposed rule

On the tenth monthly session rank sectors by returns from 253 to 22 sessions before execution. Buy three leaders and short three laggards. Scale by 8% divided by the strategy’s prior 126-day volatility, bounded at 0.25–1, with unit gross cap. Test a separate SPY hedge for estimated net beta.

## Comparison

Compare unscaled momentum and a long-only top-three allocation with BIL. Double trading and borrow costs.

## Recorded result

In 2015–2024 volatility scaling lifted the long–short sector score from 0.027 to 0.048 Sharpe, which became −0.028 at doubled costs. The beta hedge scored −0.146. Long-only rotation reached 0.447 but trailed an equally weighted static sector basket at 0.610.

## Research value

0 + 2 + 1 + 1 — The stronger long-only rotation still trailed a passive sector basket, undermining the case for active ranking.

## Sources

- [Momentum Has Its Moments](https://ciencia.ucp.pt/en/publications/momentum-has-its-moments/)
