# Timing equity exposure with an implied-minus-realized variance proxy

An implied-minus-realized variance score tests whether current option prices justify a change in equity exposure. Both sides must represent annualized variance. Mixing percentage points with decimals changes the scale by a factor of 10,000 after squaring.

## Daily estimate and weekly decision

Use a closing implied volatility index quoted in percentage points and the twenty-one most recent daily equity returns expressed as decimals. Define the following example after both closing values have arrived.

    implied = (index / 100)²
    realized = 252 × mean(daily return²)
    difference = implied − realized
    score = (difference − prior mean) / prior standard deviation

Estimate the prior mean and sample standard deviation from the preceding 252 saved daily differences, excluding today. Require full history and positive sample dispersion. For an illustrative weekly rule, after the last session of the week buy 50% equity and short 50% Treasuries for a score above +0.50. Below −0.50 hold 100% Treasuries. Otherwise reserve cash. Submit at the next open and hold to the next decision.

## A units check

With an index level of 20 and annualized realized volatility of 15%, the variance difference is 0.20² − 0.15² = 0.0175. If earlier differences average 0.0100 with standard deviation 0.0125, the current score is 0.60. A rule requiring a score above 0.50 would take its positive state. Subtracting 15 from 20 instead yields volatility points and a different ordering across observations.

Implied variance refers to a forward horizon, while trailing realized variance describes the past. Their difference combines expected changes in volatility with compensation for bearing risk. A large positive value can arise after unusually quiet trading even if the options market is ordinary. The controller may simply shift portfolio beta over time.

Compare static equity and Treasury exposure with a control matched on realized market beta. Reverse or delay the score and inspect each state’s time in market. Audit the first available index value at each weekly cutoff and check the result after doubling transaction costs.

## Research value

1 + 2 + 0 + 1 — An apparent premium can arise from unequal units and horizons.

## Method reference

- [Expected Stock Returns and Variance Risk Premia](https://ideas.repec.org/a/oup/rfinst/v22y2009i11p4463-4492.html)
- [cboe.com · vix historical data](https://www.cboe.com/tradable_products/vix/vix-historical-data)

## Project evidence

- [Timing equity exposure with an implied-minus-realized variance proxy](../../cases/study-implied-realized-variance.md)

## Related techniques

- [Tracing repeated use of a risk multiplier](../portfolio/risk-stacking.md)
- [Separating a signal from passive exposure](../design/matched-controls.md)
