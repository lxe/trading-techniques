# Generating reversible source variants for backtest sweeps

Generate source variants in private directories so every candidate starts from the same pinned tree. Store a specification for each intervention with the target file, function, expected original statement, match count and replacement. Stage an unchanged copy through the identical loader to detect environment or import differences.

Match edits against the original source. Reject overlapping changes, ambiguous matches and modifications outside the allowed files. Where formatting or indentation can change meaning, locate the statement in the parsed syntax tree and confirm its enclosing branch. Save the final diff, source digest and resolved settings. Keep failed edits in the experiment inventory.

## Removing every route into an allocation

Suppose an asset receives a fixed 25% weight in one branch, risk-scaled weights in two others and leftover funds in a fourth. Replacing a shared scaling constant may disable the two scaled paths while leaving the fixed allocation and residual purchase intact.

Construct four small states, each triggering exactly one path. Confirm the staged baseline allocates to the instrument in each state. For a removal variant, require zero resulting exposure and check where the released capital goes. Holding it as cash and redistributing it among remaining assets are different experiments.

Load identical module names under isolated import contexts. Run the variants in reverse order and require the same decisions by source digest. Also force a failed edit and a failed initialization. Neither should change the next candidate’s imports, the pinned source nor the published results of prior runs. Retain the manifest before deleting temporary directories.

## Research value

1 + 2 + 1 + 0 — A patch that misses one branch leaves an invalid removal control.

## Project evidence

- [Generating reversible source variants for backtest sweeps](../../cases/study-variant-isolation.md)

## Related techniques

- [Isolating sibling imports between strategy variants](../simulation/strategy-import-isolation.md)
- [Executing a complete candidate and cost matrix](../optimization/sweep-matrix.md)
- [Matching the effective strategy configuration](../design/resolved-baselines.md)
