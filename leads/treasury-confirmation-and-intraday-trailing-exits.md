# Treasury confirmation and intraday trailing exits

**Lead S5246**

A bond move could confirm equity direction, while trailing stops might limit losses after a breakout stalls.

## Proposed rule

Test a fixed confirmation based on TLT direction. Separately trail the intraday position by one or 1.5 units of the checkpoint volatility estimate and compare allowing or forbidding reentry after a stop.

## Comparison

Compare 2008–14 with 2015–24. Reject a confirmation rule whose useful direction flips between periods.

## Recorded result

Treasury confirmation changed direction between 2008–14 and 2015–24. Trailing stops added just 0.003–0.006 to Sharpe, and disabling reentry after a stop had no measured effect.

## Research value

1 + 2 + 1 + 1 — Treasury confirmation reverses between periods while isolating stop reentry yields no measurable effect.
