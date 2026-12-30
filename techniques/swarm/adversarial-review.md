# Giving an independent reviewer a falsifiable assignment

Ask the reviewer to attack one claim against a frozen build. Give them the exact comparator, declared selection window, full trial count, configuration and expected fields. Preserve the original decision rule so the reviewer can report a failure without negotiating a new threshold.

## Match the challenge to the claim

A claim about robustness needs nearby settings and timing shifts. Change one parameter by a fixed fraction in both directions, then move the execution clock one minute earlier and later where those observations exist. Count how many decisions actually changed. A flat score surface can mean the parameter was never read.

A claim about order safety needs event sequences. Delay an accepted ticket, deliver its fill to holdings before the callback and run an emergency exit twice. Compare the total confirmed and still-possible sales against the position. A portfolio stress report with positive cash does not exercise this interleaving.

## Close a finding

Require a smallest reproducer, the expected invariant, the first observed violation and a regression fixture. Have a different worker run the fixture against the original and corrected revisions. A patch that suppresses all trades can eliminate a duplicate order, so require the intended first order and its eventual completion as positive controls. Record any branch the fixture still cannot exercise.

## Research value

1 + 2 + 0 + 0 — Giving reviewers an executable counterexample separates a falsified claim from disagreement about aggregate performance.

## Project evidence

- [Reviewing a candidate around its selected setting](../../cases/review-surface.md)

## Related techniques

- [Testing a neighborhood around a cutoff](../validation/threshold-neighborhood.md)
- [Separating signal sampling times from execution latency](../validation/decision-clock-shifts.md)
- [Testing broker updates in different arrival orders](../validation/broker-event-order.md)
