# Sector opening dispersion and intraday persistence

**Lead L099**

The morning performance gap between sectors may predict afternoon continuation or reversal when unusually large.

## Proposed rule

At 10:00 Eastern compute nine sector midpoint returns since the open. If cross-sectional dispersion exceeds its prior 60-session median, buy two leaders and short two laggards in equal dollars at 10:01, exiting 15:50. Compare reversal and ranking by the same interval’s mean return over 20 prior sessions.

## Comparison

Remove the dispersion gate, delay entry one minute and charge bid–ask crossing plus slippage.

## Recorded result

Using midpoint fills with no costs gave opening-sector momentum 0.277 Sharpe. Crossing historical bid and ask quotes with baseline costs reduced it to −0.849 and doubled costs to −1.856. Across variants turnover of 122–249 times capital per year drove substantial execution drag.

## Research value

1 + 3 + 2 + 1 — Replacing midpoint fills with historical quote crossings and costs reversed the sign of this high-turnover sector screen.

## Project evidence

- [Opening dispersion in nine sector ETFs](../cases/sector.md)

## Related techniques

- [Separating spread, slippage and borrow](../techniques/execution/cost-ladder.md)

## Sources

- [Intraday Patterns in the Cross-Section of Stock Returns](https://ideas.repec.org/a/bla/jfinan/v65y2010i4p1369-1407.html)
