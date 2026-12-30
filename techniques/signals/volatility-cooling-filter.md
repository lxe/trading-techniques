# Volatility exposure after a spike begins to subside

A volatility cooling filter tests whether option prices remain elevated after large equity moves have started to subside. The trade takes short volatility exposure when current implied volatility still exceeds the variability of recent equity returns.

## One daily rule

After the close, compute sample standard deviations of five, ten and twenty-one daily simple equity returns. Multiply each by 100 × √252 to annualize in volatility points. Require all three closing implied volatility indices to have been published before using the signal. Let V be the one-month implied reading. Enter only if all four conditions hold.

- V is at least 18 points.
- V exceeds or equals the ten-day realized estimate plus four points.
- Five-day realized volatility is below the twenty-one-day estimate.
- Three-month implied volatility divided by six-month implied volatility is below 1.02, with a positive denominator.

For illustration, sell short a borrowable volatility futures fund at the next open for 10% of capital. Count the entry session as day one. At the fifth close and each later close, exit at the following open if any condition has failed. A missing required input blocks entry and causes an exit once the minimum hold is met. Record borrow fees and mark the actual fund.

## A second shock during the hold

Consider an implied index reading of 26 with five-, ten- and twenty-one-day realized estimates of 14, 20 and 25. The premium is six points and the shortest estimate is below the longest. Three- and six-month readings of 23 and 24 give a ratio near 0.958. The rule qualifies. If the five-day value rebounds above 25 on day two, a minimum-hold implementation remains exposed through the first five sessions. Log that forced exposure separately.

The signal is measured on options and equity returns, while an exchange-traded volatility product may hold rolling futures of different maturities. A fall in the implied index cannot establish the product’s payoff. A minimum holding period can retain a short-volatility trade through a second shock.

Compare the same instrument held continuously, a high-index threshold alone, an inverted cooling condition and a date-shifted entry. Remove the five most profitable months and inspect opening gaps during the mandatory holding period.

## Research value

0 + 1 + 0 + 1 — A declining volatility condition is a small change to a specific timing rule.

## Method reference

- [Volatility Expectations and Returns](https://ideas.repec.org/p/nbr/nberwo/28102.html)

## Project evidence

- [Volatility exposure after a spike begins to subside](../../cases/study-volatility-cooling-filter.md)

## Related techniques

- [Separating spread, slippage and borrow](../execution/cost-ladder.md)
- [Measuring dependence on a single crisis](../validation/event-concentration.md)
