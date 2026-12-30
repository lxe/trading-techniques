# Excluding unusually large overnight gaps

**Lead S4778**

An opening move may exhaust the price adjustment before a breakout entry becomes eligible.

## Proposed rule

Divide the absolute overnight Nasdaq gap by 14-day realized daily volatility. Allow entries only below or at 1.5, 2 or 2.5 volatility units. Preserve the existing direction rule.

## Comparison

Compare accepted and skipped opportunities by year. None of the three caps improved the full result and at most two years benefited.

## Recorded result

The three overnight gap caps reduced intraday Sharpe from 2.138 to 2.042–2.129. None improved more than two of seven years.

## Research value

0 + 1 + 0 + 1 — Three normalized gap cutoffs fail in most years, a routine exclusion test.

## Related techniques

- [Conditioning new entries on the overnight gap](../techniques/signals/gap-alignment.md)

## Related leads

- [Opening-gap direction and morning entry windows](opening-gap-direction-and-morning-entry-windows.md)
