# Testing a selected result against the best chance improvement

After a search, ask how often the best result in an entire family could arise under a centered return model. Preserve cross-strategy dependence by drawing the same session blocks for every candidate.

Align daily candidate-minus-control returns on one calendar. Compute each row’s mean and a block-based standard error of that mean. Subtract the original row mean from every observation. In each replicate sample contiguous blocks from these centered rows and divide each resampled mean by its original standard error. Exclude zero-error rows with a recorded reason.

Save the largest ratio in each replicate. For a positive-direction test compare those maxima with the selected row’s original mean divided by its standard error. A finite-sample estimate is `(1 + number of maxima at least as large) / (1 + replicate count)`. Subtract the 95th percentile of the maxima times the selected standard error from the original mean for a simultaneous lower bound.

## Interpreting the adjustment

An overlay winner earned 0.517 basis points per day over its control with a block standard error of 0.501. Under 20-session blocks the one-sided pointwise p-value was 0.14675. Against the maximum across 9,216 supplied alternatives it became 0.993. The simultaneous lower bound was −1.298 basis points a day.

This calculation conditions on the realized candidate family. It cannot regenerate the adaptive discovery process or account for undocumented abandoned searches. Arithmetic daily lift also differs from a penalized growth score.

Include uniform controls, duplicate outcomes and zero-trade days. Fix the winner before resampling, record the seed and report degenerate rows. Check that the adjusted p-value is at least the pointwise value for the same statistic and draws.

## Research value

2 + 3 + 1 + 1 — A winning statistic selected from thousands of alternatives needs a different comparison distribution.

Reproducibility 2/2 — Recalculate the highest lower bound using the recorded estimates and critical values. This does not rerun the bootstrap. Run `python3 examples/optimizer/check.py`.

## Project evidence

- [Selection adjustment within the first population](../../cases/optimizer-audit.md)

## Related techniques

- [Paired block intervals for incremental performance](../validation/paired-bootstrap.md)
- [Counting selection opportunities and stress reruns](../validation/trial-counts.md)
- [Accelerating block resampling with session multiplicities](../optimization/block-multiplicities.md)
- [Genetic search, uniform sampling and the cost of screening out candidates](../../guides/optimizer.md)
