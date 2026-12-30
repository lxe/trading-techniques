# Reporting data integrity and portfolio feasibility separately

Give each simulator check its own result. Store its scope, numerator, denominator, comparison operator, threshold, measured value and supporting event IDs. A status should distinguish a failed check, missing observations, a check inapplicable to this model and a passed check.

Imagine a replay with 1,000 matched decision times, 84 submitted orders and 83 traced fills. All decisions use completed bars. One cancellation was logged without a terminal status and the ledger has an unexplained position at the close. A positive average return says nothing about that unresolved order.

Record the timing result against 1,000 decisions, the order reconciliation against 84 submissions and the position check against each closing snapshot. Preserve the original order trace when a corrected export later explains the cancellation. The second receipt can close the accounting issue without supplying evidence for a separate statistical threshold or a larger account size.

## Combining mandatory checks

Reject the claim when a required check fails. If none fails but one lacks observations, mark it incomplete. Declare applicability from the configuration before running the experiment. A cash account with no borrowing facility may omit a borrowing-rate calculation, but a test of short-cover logic with zero covers has no coverage. Include both situations in the test suite.

## Research value

0 + 2 + 0 + 1 — Independent gate results prevent an attractive return from hiding an incomplete test.

## Project evidence

- [Filing receipt and earnings drift](../../cases/filings.md)
- [Missing intraday activity in historical stress](../../cases/activity.md)
- [Tail risk overlay with conflicting objectives](../../cases/insurance.md)

## Related techniques

- [Checking which components ran during a stress window](../validation/stress-coverage.md)
- [Freezing a hypothesis before validation](../design/frozen-tests.md)
- [Checking data eligibility before a simulation starts](../data/data-eligibility-matrix.md)
