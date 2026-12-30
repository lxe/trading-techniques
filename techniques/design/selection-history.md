# Tracking reused data and sign reversals

Identify which historical intervals influenced a rule before calling a window unseen. For every result, chart or summary used to make a decision, record the time range, instruments, reviewer decision and resulting candidate ID. Link each candidate to any earlier variants that inspired it.

An analyst plots daily performance for 2019–23 and notices that all the losses cluster in 2022. A teammate later trains only on 2019–21, adds an inflation filter and labels 2022 a test year. The fitting code never loaded 2022, yet the choice to add the filter already used that year.

Attach a record to the plot with its visible dates, the assets shown and the decision it informed. A subsequent run inherits that exposure through the filter’s parent experiment. Keep 2022 in the diagnostic report and reserve an unexamined period for a claim about generalization. A different researcher or optimizer seed does not erase the earlier view.

## Inherited data use

Walk the parent links and union the intervals that informed the candidate or its comparison rule. Save the intersection with each proposed evaluation window. An overlap is a reason to label that comparison exploratory. If access history is incomplete, record the uncertainty. Reversing the sign after a failed test still inherits the original window.

## Research value

2 + 3 + 1 + 1 — A supposedly unseen interval can influence a choice through an earlier plot or rejected parent.

## Project evidence

- [Overnight shock continuation](../../cases/overnight.md)
- [Cross-sectional perpetual futures momentum](../../cases/crypto.md)
- [Trial counts and model selection audit](../../cases/selection.md)

## Related techniques

- [Freezing a hypothesis before validation](../design/frozen-tests.md)
- [Counting selection opportunities and stress reruns](../validation/trial-counts.md)
- [Reconciling renamed hypotheses across independent research logs](../design/hypothesis-identity.md)
- [Switching inflation sensitivity with a market-based shock proxy](../signals/commodity-bond-beta.md)
