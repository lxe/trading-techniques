# Precomputing a cheap overlay for candidate generation

Use a cheap first pass to rank an intraday addition to a larger strategy. Separate arrays that depend on market observations from state that depends on a particular candidate’s orders.

Build one feature tensor per timing schedule with day, instrument and checkpoint axes. Supply trailing volatility and session-specific flattening times separately. A compiled loop can then replay a batch of parameter vectors using only numeric arrays, accumulating daily net returns and turnover. Reset position and entry counters at the session boundary only if the strategy actually ends flat.

For six offsets, two instruments and thirteen checkpoints, prepare 156 checkpoint locations per day. When two proposals differ only in risk split, both can read the same price features. Compute quantities and costs inside each proposal. Run the entire batch a second time with a longer execution lag and higher slippage.

## A check on reuse

Compare two settings that differ only in checkpoint timing. A quote arriving between those times must affect only the later feature snapshot. If a feature uses the last entry price, move it into the candidate loop because a change of sizing can decide whether the entry filled.

A standalone intraday overlay has no competition for buying power with longer-lived positions. Even exact reproduction of an isolated signal cannot establish whole-account performance. A schedule change may also alter feature availability.

Compare a few proposals with a transparent scalar implementation, including half days, missing features and a second entry in one direction. Recheck the ranking with the full account. Log the rejected proposals too if the screen itself needs an audit.

## Research value

2 + 2 + 1 + 0 — Precomputation speeds up intraday searches but omits competition for portfolio cash.

Reproducibility 2/2 — Count positive standalone scores and compare the same proposals against the growth controls. Run `python3 examples/optimizer/check.py`.

## Project evidence

- [Compiled intraday development model](../../cases/optimizer-fast.md)

## Related techniques

- [Precomputing a feature panel for pre-close decisions](../simulation/causal-feature-panel.md)
- [Ranking settings by paired growth and asymmetric risk penalties](../optimization/stress-fitness.md)
- [Auditing a surrogate by replaying rejected proposals](../optimization/screen-recall.md)
- [Separating prepared replay speed from end-to-end latency](../optimization/prepared-replay.md)
- [Genetic search, uniform sampling and the cost of screening out candidates](../../guides/optimizer.md)
