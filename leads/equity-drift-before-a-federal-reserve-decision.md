# Equity drift before a Federal Reserve decision

**Lead L193**

A scheduled policy statement may concentrate compensation for holding equities during the preceding day.

## Proposed rule

Use the published policy calendar. Enter SPY at 14:01 or 15:55 Eastern the prior session and exit at 13:55 on decision day before a 14:00 release. Test 35% and 50% allocations with explicit reserve funding.

## Comparison

Compare the following day and ordinary Wednesdays. Replay competing orders under the same gross cap to detect displacement.

## Recorded result

Over 79 policy meetings, the 14:01 to 13:55 window averaged 22.4 bp per event. In the subsequent account replay, competition for gross exposure reduced portfolio Sharpe by 0.013–0.036.

## Research value

2 + 3 + 2 + 1 — Precisely timed policy trades fail when their demand for existing capital is included.

## Project evidence

- [Equity drift before scheduled announcements](../cases/event.md)

## Related techniques

- [Testing a new strategy in a shared account](../techniques/portfolio/marginal-contribution.md)
- [Defining event windows in exchange sessions](../techniques/signals/session-calendar.md)

## Related leads

- [Equity returns immediately before scheduled policy decisions](equity-returns-immediately-before-scheduled-policy-decisions.md)

## Sources

- [The Pre-FOMC Announcement Drift](https://www.newyorkfed.org/research/staff_reports/sr512.html)
