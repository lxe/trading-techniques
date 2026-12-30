# Persistence of sector-adjusted stock momentum

**Lead L048**

Small repeated residual moves may convey different information from a few large jumps.

## Proposed rule

At month-end regress 252 daily stock returns on market and sector returns with an intercept. Skip the latest 21 sessions. Standardize summed residuals by residual volatility times √231. Multiply the momentum sign by the fraction of negative residuals minus the fraction positive. Within each sector retain the lower half of that measure and trade opposite momentum quintiles next session.

## Comparison

Compare a 65/35 composite rank, wider retention bands and quarterly selection.

## Research value

2 + 2 + 1 + 0 — Conditioning on residual sign frequency gives a precise test of persistent drift versus isolated jumps.

## Sources

- [Residual momentum](https://ideas.repec.org/a/eee/empfin/v18y2011i3p506-521.html)
- [Frog in the Pan: Continuous Information and Momentum](https://ideas.repec.org/a/oup/rfinst/v27y2014i7p2171-2218..html)
- Frog in the Pan: Continuous Information and Momentum · `src-b1860b8a7c99`
