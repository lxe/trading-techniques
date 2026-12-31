# Mortgage bond carry when Treasury volatility is low

**Lead W018A**

A mortgage fund may earn more than comparable Treasuries when interest-rate volatility is low and borrowers’ refinancing choices are less disruptive.

## Proposed rule

Hold MBB when the last available MOVE bond volatility index is below its 63-session average or below 100. Otherwise use IEF or Treasury bills. In a separate comparison offset MBB’s estimated duration with a short position in IEF.

## Comparison

Compare with constant exposure and a duration-matched alternative. Track changes in mortgage duration as rates move so the hedge does not silently become a directional rate position.

## Recorded result

Ten development variants gave −1.47 to −0.14 standalone Sharpe over 2015–2024. A separate twelve-variant comparison also found all results negative, with cash portfolio Sharpe changes between −0.172 and −0.015.

## Research value

1 + 2 + 1 + 1 — The calm-market filter failed against both a reserve asset and Treasury exposure, including variants designed to remove directional rate risk.

## Related techniques

- [Defensive allocation by stock–bond correlation and yield changes](../techniques/portfolio/defensive-asset-routing.md)

## Related leads

- [Rate-hedged credit dislocation](rate-hedged-credit-dislocation.md)
- [Credit selection after outperformance versus Treasuries](credit-selection-after-outperformance-versus-treasuries.md)
