# Ranking stocks by the frequency of overnight gains that reverse

Count how often a stock opens above its previous close and then declines between open and close. For each valid session d, compute g = open[d] / close[d−1] − 1 and r = close[d] / open[d] − 1. The score is the fraction of valid sessions satisfying g > 0 and r < 0. Compute it after the final observation and trade on the next eligible session. This is a monthly cross-sectional hypothesis about subsequent stock returns. It does not require predicting the direction of tomorrow morning’s gap.

## Counting reversals

In a twenty-session window, a stock with eight qualifying reversals scores 0.40. A peer with three qualifying reversals scores 0.15, even if one of those reversals was enormous. An intensity variant can rank the average of −g × r on qualifying days. That alternative changes the question. It can favor the second stock and needs an explicit policy for windows containing no qualifying events.

For a deterministic example, require eighteen valid sessions out of the latest twenty. Use the actual number of valid sessions as the denominator. A stock with nine positive gaps of which three reverse over eighteen valid sessions scores 3/18. Dividing by nine would estimate reversal frequency conditional on a positive gap. A stock with no qualifying reversal gets a frequency of zero. For the separate intensity ranking, mark such a stock unscored because there are no conditional observations.

## Example monthly portfolio

At month-end freeze industry groups known on that date. Within each group of at least eight eligible stocks, buy the lowest frequency quartile and sell short the highest, testing the hypothesis that repeated reversals predict weak subsequent returns. Round counts down, break ties by stable identifier and balance long and short dollars within each group. Divide gross capital equally across groups. Enter at the next open and hold to the next monthly rebalance. Treat the opposite direction as a separate test.

An unadjusted split or a stale opening print changes both return components. Price adjustments must use the same share basis on either side of the overnight interval. Sector composition, opening volatility and overnight drift can dominate the frequency statistic. A sample built from present-day index members can also remove failed companies.

Record counts of eligible sessions per stock and refuse rankings below a minimum. Compare within-sector top and bottom quartiles with a control ranking on opening volatility alone. Rebuild the portfolio with one extra day of delay, realistic stock borrow and rank buffers. Report the two legs separately to expose concentration in hard-to-borrow shorts.

## Research value

1 + 1 + 0 + 1 — Counting direction reversals is a small extension to a session return panel.

## Project evidence

- [Ranking stocks by the frequency of overnight gains that reverse](../../cases/study-overnight-reversal-frequency.md)

## Related techniques

- [Separate entry and retention ranks](../signals/rank-retention.md)
- [Separating a signal from passive exposure](../design/matched-controls.md)
