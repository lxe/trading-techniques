# Minute-level retest of sector fund breakouts

**Lead S5175**

A sector fund might capture intraday continuation beyond the existing Nasdaq trade.

## Proposed rule

Apply identical opening-range and time-of-day breakout rules to GDX, XLE, XLF and XLK on 2016–24 minute bars. Introduce a one-minute execution delay and keep the signal parameters unchanged.

## Comparison

Invert entries and remove 2022. Check whether successful individual signals collide with overnight positions in the same fund or worsen total drawdown.

## Recorded result

At doubled costs, GDX, XLE and XLF had negative standalone Sharpe. XLK reached 0.78 but increased portfolio drawdown from 6.47% to 6.61% and reduced Sharpe by 0.0115 without 2022.

## Research value

2 + 2 + 1 + 1 — The strongest delayed sector breakout deepens account losses and fails when one crisis year is removed.

## Related leads

- [Leveraged sector flows and intraday breakouts](leveraged-sector-flows-and-intraday-breakouts.md)
