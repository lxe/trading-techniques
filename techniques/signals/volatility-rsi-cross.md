# Entering a volatility hedge only on the first threshold crossing

A volatility hedge triggered by a momentum oscillator buys a volatility-linked instrument when its recent gains first dominate its recent losses. Compute the relative strength index on the tradable series. For a simple rolling version, sum gains G and absolute losses L over the preceding n changes and calculate 100G / (G + L). A Wilder-smoothed version uses recursively averaged gains and losses. A trigger requires yesterday’s index below the cutoff and today’s at or above it. The earliest order follows the observation.

## Example with a five-change window

Use split-adjusted closes and calculate changes in price units. Positive changes contribute to gains and negative changes contribute their absolute magnitude to losses. Zero changes contribute to neither. For Wilder smoothing, initialize each average as its first five-change arithmetic mean, then replace it with (4 × previous average + current contribution) / 5. Use these averages in place of the sums. Set a reading with zero total gains and losses to 50. Require two valid readings before detecting a crossing.

For changes of +1, +2, −1, +1 and +2, the simple rolling sums are G = 6 and L = 1, giving 85.71. With a cutoff of 80, a previous reading below 80 permits entry. A reading of 84 yesterday would produce no trade. If the index stays above 80 for four sessions, a one-day holding rule still opens only once.

## Hedge accounting

For illustration, prepare a purchase equal to 5% of capital after the crossing close. Use the first tradable open next session and sell at that session’s scheduled close. Cancel an unfilled entry if the opening auction is unavailable. Track the reserve return forgone for that interval and include both sets of trading costs. A missing exit must leave a marked position in the account until liquidation is possible.

A volatility surge recorded at the close may already include most of the payoff a hedge was intended to capture. Trading that close with a signal computed from it can reverse the apparent economics. The return on a fund holding futures also depends on maturity composition, so substituting a spot volatility index does not reproduce the hedge.

Compare new crossings with all above-threshold days, and score next-session returns net of the reserve asset sold to fund the trade. Publish event counts, average gain, worst loss, and the result with the largest crisis removed. Check both smoothing conventions and specify how an untradable next open is handled.

## Research value

0 + 1 + 0 + 1 — A threshold crossing is easy to reconstruct once initialization and ties are settled.

## Method reference

- [Timing Volatility with RSI – A Potential Crisis Hedge for Equities](https://quantpedia.com/timing-volatility-with-rsi-a-potential-crisis-hedge-for-equities/)

## Project evidence

- [Entering a volatility hedge only on the first threshold crossing](../../cases/study-volatility-rsi-cross.md)

## Related techniques

- [Measuring dependence on a single crisis](../validation/event-concentration.md)
- [Separating spread, slippage and borrow](../execution/cost-ladder.md)
