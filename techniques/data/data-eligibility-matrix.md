# Checking data eligibility before a simulation starts

Decide whether the available data can support the specified experiment before starting the simulator. Generate the required observations from the frozen strategy configuration and exchange calendars. Discovering files first can silently remove a missing instrument from the denominator.

## Define the required rows

For every instrument, record its eligible listing interval, session calendar, resolution, required fields, lookback and decision schedule. Include warmup observations before the first scored session. If membership changes, use the membership information available at each decision. Treat unknown listing coverage as unresolved, rather than assuming the instrument was absent.

Expand the schedule into unique expected keys. A session check uses `(instrument, session)`. A quote check also needs the checkpoint, quote type and maximum allowable age. Keep separate expectations for corporate actions and price adjustment metadata.

## Match observations to requirements

At each checkpoint use the latest quote available by the specified cutoff. A proposed two-sided quote test requires positive prices and sizes, bid no higher than ask and quote age within the preset limit. Record missing, late, stale, crossed and incomplete observations separately. Mark optional inputs and permitted substitute providers explicitly. A fallback must satisfy the same time and quality checks.

For example, three instruments active for twenty sessions require 60 instrument-session pairs. If one pair is absent, session coverage is 59/60. Another instrument with rows every day but no valid entry quotes has 20/20 session coverage and 0/20 checkpoint coverage. Report both denominators.

## Enforce the run policy

Save each unmet requirement and the action taken. For a strict run, return a nonzero exit status on any unmet mandatory requirement. For a strategy designed to skip unavailable inputs, preserve those dates and log the skips for the activity audit. Delete a warmup file and blank just the opening quotes in separate fixtures. Each should produce its own failing key and prescribed action.

## Research value

0 + 2 + 0 + 0 — Separating missing inputs from inactive signals prevents silent changes in the tested universe.

## Project evidence

- [Checking data eligibility before a simulation starts](../../cases/study-data-eligibility-matrix.md)

## Related techniques

- [Checking which components ran during a stress window](../validation/stress-coverage.md)
- [Reporting data integrity and portfolio feasibility separately](../design/separate-verdicts.md)
