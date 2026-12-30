# Standardizing an overnight move for a cash-open test

A standardized overnight shock measures the move before the cash market opens relative to ordinary variation over the same hours. It can be tested for continuation or reversal. Declare the direction in advance and keep the two tests separate.

## Example with a futures contract

Use the last completed observation by 16:00 New York time on the prior cash session and by 09:25 on the current one. Require a current quote at each cutoff and the same contract identifier. Skip a missing pair, an early close or a contract change unless a specific roll convention has been set.

Compute morning price divided by afternoon price minus one. Divide by the sample standard deviation of the preceding twenty valid overnight returns, without subtracting their mean. Require nonzero dispersion. When the absolute score reaches two, a continuation trade takes the sign of the return and a reversal takes the opposite side. For illustration enter one contract at the first executable 09:30 quote and exit at 10:30.

## Separating trigger and fill

Suppose a futures contract trades at 4,000 at the afternoon cutoff and 3,940 at the morning cutoff, a decline of 1.5%. The preceding 20 returns measured between those same cutoffs have a standard deviation of 0.6%. The standardized move is −2.5. A fixed two-standard-deviation trigger fires. An opening recovery to 3,980 would reduce the move to −0.5%, below the trigger if the cash open were used instead.

Reserve separate fields for the morning observation and the first executable price. If a hypothetical long reversal order fills at 3,970 and exits at 3,990, it captures 20 points before costs. Crediting it with 50 points would include the move from 3,940 to 3,970 that occurred before the fill. As a test, alter the opening recovery while keeping all earlier prices fixed. The signal must stay unchanged, but the realized return can change materially with the entry price.

Changing the cutoff from premarket to the cash open changes the information set. Reversing a failed forecast after viewing returns creates another hypothesis, even when all numbers stay fixed.

Compare continuation and reversal at the same observation and execution times. Report gross points, gains after contract multiplier and costs, and the number of separate sessions. Shift the score by one session and delay entry one minute as separate controls.

## Research value

1 + 1 + 0 + 1 — The shock must be computable before the affected position changes.

## Project evidence

- [Overnight shock continuation](../../cases/overnight.md)

## Related techniques

- [Keeping futures signals on identifiable contracts](../data/contract-identity.md)
- [Tracking reused data and sign reversals](../design/selection-history.md)
