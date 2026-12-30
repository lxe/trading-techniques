# Cross-validating the rank of a selected strategy

Measure how often the best strategy on one set of periods falls below the middle of its peers on the remaining periods. This is a diagnostic of selection stability. Some training sets include dates later than their test sets, so keep a separate chronological evaluation.

## Build a common score panel

Collect aligned net returns for the full candidate set, including rejected alternatives. Fix the score and its direction, funding series, costs and development window. For example, use mean daily excess return divided by its sample standard deviation, with higher values preferred. Keep flat days. Declare how to handle undefined scores before comparing candidates. Do not silently drop a different set of strategies in each split.

Divide the calendar into an even number of contiguous blocks of nearly equal size. Assign any remainder in a fixed order and store the boundaries. The following method scores existing return streams. It does not retrain a forecasting model on each split.

## Rank the selected candidate

1. Enumerate every choice of half the blocks as training data. Use the complementary blocks for testing.
2. Compute each training score from the selected daily observations. Pick the highest score with a fixed tie break, such as the lowest stable candidate ID.
3. Rank that same candidate among all test scores, best first. Give tied test scores their average rank. With M candidates, count a below-median result only if the rank exceeds `(M + 1) / 2`.
4. Save both block sets, winner, test rank and any undefined comparisons. Report the fraction below median among valid splits and the total number attempted.

Six blocks give twenty directed choices of three. With four candidates, rank three is below the median. Fourteen such failures among twenty valid splits give 70%. The splits reuse dates and are dependent. Report the full rank distribution and repeat at stressed costs. A panel limited to published milestones can leave most selection opportunities unmeasured.

## Research value

2 + 2 + 2 + 1 — Complementary rank tests expose unstable winners across related searches.

## Method reference

[Bailey et al., The Probability of Backtest Overfitting](https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf)

## Project evidence

- [Trial counts and model selection audit](../../cases/selection.md)

## Related techniques

- [Counting selection opportunities and stress reruns](../validation/trial-counts.md)
- [Paired block intervals for incremental performance](../validation/paired-bootstrap.md)
