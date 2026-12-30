# Alternating weeks around monetary policy meetings

**Lead S1327**

A recurring policy cycle may concentrate returns in alternating weeks after scheduled meetings.

## Proposed rule

Anchor the weekly count to the official FOMC calendar. Compare even-week and odd-week returns in S&P 500 futures and ten-year Treasury futures across the 2005–2026 history.

## Comparison

Separate the period after 2016 and test whether the contrast retains its sign across subsequent subperiods.

## Recorded result

The alternating-week S&P 500 futures spread scored 0.191 Sharpe in 2005–2026. Every reported period after 2016 was negative, including −0.75 in 2017–2019 and −0.34 in 2024–2026. The Treasury version scored −0.192 overall.

## Research value

1 + 2 + 1 + 1 — The meeting-week spread changes sign in every later period, a useful calendar check with a routine split.

Reproducibility 1/2 — The project’s futures screen reports Sharpe by subperiod. The last row overlaps the preceding one. The original weekly returns are unavailable.

| S&P 500 even minus odd weeks | Sharpe |
|---|---|
| 2005–2026 | 0.191 |
| 2017–2019 | −0.75 |
| 2020–2023 | −0.48 |
| 2024–2026 | −0.34 |
| 2025–2026 | −0.35 |

## Related techniques

- [Defining event windows in exchange sessions](../techniques/signals/session-calendar.md)

## Related leads

- [Equity returns immediately before scheduled policy decisions](equity-returns-immediately-before-scheduled-policy-decisions.md)

## Sources

- [Federal Reserve historical meeting materials for the Federal Open Market Committee](https://www.federalreserve.gov/monetarypolicy/fomchistorical)
