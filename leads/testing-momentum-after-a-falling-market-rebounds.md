# Testing momentum after a falling market rebounds

**Lead S5274**

Rapid market recovery after a decline can reverse the relative performance of earlier momentum leaders.

## Proposed rule

Identify periods when SPY has a negative 252-session return but a positive 21-session return. Separately require a negative annual return and a price above its 200-day average. Measure the existing portfolio in each subset.

## Comparison

Check whether losses actually concentrate in either rebound definition before introducing another defensive adjustment.

## Recorded result

The existing strategy already recorded Sharpe of 1.95 when annual SPY returns were negative but 21-day returns were positive. Using price above the 200-day mean instead gave 1.27. The diagnostic identified no need for a new guard.

## Research value

1 + 3 + 0 + 1 — A quick baseline check in two rebound states avoids building protection against an unobserved loss.
