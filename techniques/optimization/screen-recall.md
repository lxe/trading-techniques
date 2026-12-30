# Auditing a surrogate by replaying rejected proposals

Measure how many eligible portfolios a cheap screen would discard before using it to prune a search. Treat the full replay as the reference classification. Freeze both the proposed cutoff and the complete set of settings.

Freeze the complete proposal ledger before running the expensive simulator. Replay rejected and selected settings against the unchanged portfolio under the same account-size and execution matrix. Count false negatives for each individual gate as well as the joint gate. Use this comparison to decide whether the fast score is safe for early pruning.

If the screen retains 40 of 100 candidates and the full replay accepts eight, six of them retained, recall is 6/8 and precision is 6/40. The two missed settings matter even if the top-ranked candidate passes. A missing replay is unknown and belongs outside both counts until resolved.

## When nothing qualifies

A whole-account replay of 73,728 settings found 1,808 that beat all four growth controls. Every one raised volatility in at least one comparison. Only 111 of those 1,808 had positive standalone scores. A positive-score cutoff would have discarded 1,697 (93.86%). Of the 125 proposals above the cutoff, 14 failed the growth comparison. The reason for failure was observable only because the replay retained every risk delta.

If no proposal passes the full rule, recall has a zero denominator. Reporting perfect recall in this case turns an empty feasible set into evidence of good ranking.

Join on run and row ID and verify all parameters match. Compute a two-by-two table for each criterion with missing replays counted separately. Compare the acceptance rate of high- and low-ranked proposals, and report joint recall as undefined if appropriate.

## Research value

2 + 3 + 1 + 1 — Replaying discarded settings can expose whole classes of winners lost to a cheap approximation.

Reproducibility 2/2 — Recompute growth recall, precision and joint failures across all 73,728 proposals. Run `python3 examples/optimizer/check.py`.

## Project evidence

- [Rechecking the complete overlay ledger](../../cases/optimizer-whole.md)

## Related techniques

- [Precomputing a cheap overlay for candidate generation](../optimization/overlay-screen.md)
- [Testing account size with discrete positions](../portfolio/scale-ladder.md)
- [Ranking a proposal by its weakest account scenario](../optimization/worst-case-ranking.md)
- [Genetic search, uniform sampling and the cost of screening out candidates](../../guides/optimizer.md)
