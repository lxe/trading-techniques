# Distinguishing front-end easing from a rise in long yields

A steepening yield curve means the long yield rises relative to the short yield. To isolate steepening driven by falling short rates, track both the slope and its components. One specification requires a ten-year minus two-year spread that has been at most 25 basis points within the past 252 observations, a two-year yield decline of at least 15 basis points over 21 observations, and an increase in slope of at least 10 basis points over the same interval. Only published observations can enter those comparisons.

Use yields in basis points, where one percentage point equals 100 basis points. Align both series by observation date, then schedule the calculation after both values have been published. For illustration, let t be the latest common date available at the close. Compare t with t − 21 and take the minimum spread over t − 251 through t inclusive. Ignore missing pairs and count aligned observations. An unchanged publication cannot trigger a second entry.

## Two curves with the same slope change

If the two-year yield moves from 4.50% to 4.25% while the ten-year moves from 4.60% to 4.50%, the spread widens from 10 to 25 basis points. The short yield fell 25 basis points, so the event qualifies. A ten-year move from 4.60% to 4.75% with unchanged short rates gives the same slope change but fails the easing test. A simulated steepener buys short-maturity duration and sells longer maturity exposure.

## Sizing a curve trade

For example, suppose one unit of the short-maturity instrument loses 18 currency units when its yield rises one basis point and the long-maturity instrument loses 72. Buy four units of the first and short one of the second. A one-basis-point parallel rise then has approximately zero net first-order effect. Under a 25-basis-point short-rate decline and 10-basis-point long-rate decline, the corresponding linear estimate is 4 × 18 × 25 − 72 × 10 = 1,080 before carry, convexity and costs.

For a test of isolated episodes, enter at the next open on the first qualifying observation. Close at the next open after the spread returns to its entry-signal level or below, or after twenty held sessions, whichever comes first. Require one nonqualifying observation before rearming.

Volatility matching gives each instrument a comparable estimated contribution to risk. It does not necessarily offset the dollar value of a basis-point yield change. A shift in relative volatility or an unadjusted contract roll can dominate the small spread return. Several consecutive active dates often describe one policy episode.

Count independent entries and report performance by episode. Compare against a shifted trigger, a long-rate-driven steepening signal and duration-matched total-return funds. Freeze exit thresholds and a maximum holding period so a single long episode cannot silently determine the strategy.

## Research value

1 + 1 + 0 + 1 — The slope change alone cannot identify which maturity moved.

## Method reference

- [Yield curve and recession risk · NBER working paper 5379](https://www.nber.org/papers/w5379)
- [home.treasury.gov · treasury yield curve methodology](https://home.treasury.gov/policy-issues/financing-the-government/interest-rate-statistics/treasury-yield-curve-methodology)

## Project evidence

- [Distinguishing front-end easing from a rise in long yields](../../cases/study-bull-steepening-trigger.md)

## Related techniques

- [Keeping futures signals on identifiable contracts](../data/contract-identity.md)
- [Separating a signal from passive exposure](../design/matched-controls.md)
