# Counting selection opportunities and stress reruns

Reconstruct how many choices were available when a strategy was selected. Count a new opportunity whenever the researcher could keep one performance result in preference to another. Separate that count from the work needed to execute and validate each choice.

## Record three identities

| Identity | Contents |
|---|---|
| Candidate | Stable rule ID, parent, family, decision date and changes in sign, lookback, universe, sizing or other selectable settings |
| Evaluation cell | Candidate plus the fixed data window, cost scenario, balance and other required test conditions |
| Run | One execution of a cell, including code and data revisions, seed, completion status and output fingerprint |

Record the acceptance criterion before running a grid. Retain failures and rejected variants, noting whether any score was visible before a failure. Save a normalized rule fingerprint and a separate fingerprint of the dated return stream. Two rules can produce identical trades on one quiet interval while representing different research choices.

## Reconcile the search

Ten thresholds at three mandatory costs and two mandatory balances produce ten candidates and sixty evaluation cells. Repeating every job once for determinism gives 120 runs. If either balance could be selected using the results, there are twenty threshold–balance choices with three mandatory cost checks each. The same sixty cells now represent a broader search.

A second family that reuses four thresholds but adds a new entry rule contributes four more candidate rules under the first policy. Include the parent and parameter changes even for variants discarded before publication. If a bug correction changes the rule after results were inspected, keep both versions and document what the researcher had already seen.

Report counts by family and decision date, distinguishing planned cells, attempted runs and comparisons actually inspected. Dependence between alternatives affects effective trial counts. Evaluate that uncertainty separately instead of treating every execution as independent.

## Research value

2 + 3 + 1 + 1 — Separating decisions from reruns prevents understated or inflated selection burdens.

## Project evidence

- [Trial counts and model selection audit](../../cases/selection.md)
- [Dynamic exposure multiplier retired after audit](../../cases/leverage.md)

## Related techniques

- [Sensitivity of the deflated Sharpe ratio](../validation/deflated-sharpe.md)
- [Tracking reused data and sign reversals](../design/selection-history.md)
- [Encoding a search grid without replacement](../optimization/grid-encoding.md)
- [Measuring optimizer performance against random search](../optimization/equal-budget-search.md)
- [Testing a selected result against the best chance improvement](../optimization/selection-maxima.md)
