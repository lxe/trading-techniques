# Precomputing a feature panel for pre-close decisions

To share precomputed features across a parameter sweep, tag every matrix with the information cutoff used to build it. Align rows by exchange session and columns by instrument. Store the last valid price available at the decision checkpoint in `mark` and completed daily closes in `close`. Record availability separately for each cell.

## Features available before the close

For zero-based session `t`, lookback `L` and one instrument, define `prefix[t]` as the sum of closes strictly before `t`. A valid-count prefix over the same dates lets the builder reject incomplete windows.

```text
prior_mean = (prefix[t] − prefix[t−L]) / L
change = mark[t] / close[t−L] − 1
return[i] = close[i] / close[i−1] − 1
volatility = sample_std(return[t−L : t])
```

The return slice excludes index `t`. It needs `L+1` completed closes, one more than the prior mean. Check bounds before slicing, require positive denominators and mark insufficient data unavailable. Do not let a negative array index silently select the last observation.

Suppose three completed closes are 100, 102 and 101. Today’s checkpoint is 103 and the eventual close is 97. The prior three-session mean is 101 and the checkpoint change is +3%. Substituting the final close produces −3%. With only those three completed closes, a three-return volatility remains unavailable.

Key the panel by source version, calendar, instrument order, price adjustments, checkpoint and feature definitions. Rebuild a copy after changing today’s final close and every later observation. Require identical earlier features, validity masks and orders through the checkpoint. Then change the checkpoint mark itself and require the change feature to respond.

## Research value

2 + 3 + 1 + 1 — Perturbing later closes tests whether a shared feature cache can change earlier weights across an entire search.

## Project evidence

- [Precomputing a feature panel for pre-close decisions](../../cases/study-causal-feature-panel.md)

## Related techniques

- [Testing history queries at the decision clock](../data/history-boundary.md)
- [Testing that later prices cannot change submitted orders](../simulation/fill-perturbation.md)
- [Precomputing a cheap overlay for candidate generation](../optimization/overlay-screen.md)
