# Equity expiration-week unwind

**Lead S1392**

Dealer positioning may unwind after options expiration and reverse recent equity moves.

## Proposed rule

Test a three-session fade of expiration-week performance across equity futures and fund baskets. Compare with conditioning the trade on the VIX to three-month VIX ratio. Record overlapping calendar effects and separate the different instruments.

## Comparison

Move the trigger to the fourth Friday and measure correlation with conditional month-end rebalancing.

## Recorded result

The three-session futures fade scored 0.416 Sharpe, close to the fourth-Friday placebo at 0.334. The volatility-curve-conditioned version scored only 0.076. The calendar comparison did not isolate an expiration effect.

## Research value

2 + 2 + 1 + 1 — A neighboring Friday nearly reproduces the expiration fade, giving a useful calendar placebo.

## Related leads

- [Switching to inverse equity exposure after expiration week](switching-to-inverse-equity-exposure-after-expiration-week.md)
- [Monthly options expiration and subsequent reversal](monthly-options-expiration-and-subsequent-reversal.md)
- [Technology rebound after options expiration](technology-rebound-after-options-expiration.md)

## Sources

- [Cboe Volatility Index history (VIX, API download)](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv)
- [Cboe three-month volatility index history (VIX3M, API download)](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX3M_History.csv)
