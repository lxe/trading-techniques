# Two-sided Treasury calendar flow

**Lead L067**

Month-end duration demand and early-month supply pressure may favor opposite trades in the same bond basket.

## Proposed rule

Use an exchange calendar with zero sessions remaining on the final day. At 15:55 Eastern buy 60% TLT and 40% IEF with five sessions remaining, exiting on the final close. Short the same mix on session two and cover at session seven’s close.

## Comparison

Move the short entry to session three, charge 0.60% annual borrow and count both signs toward gross exposure.

## Evidence limitation

The paired Treasury calendar rule reported a Sharpe ratio of 0.898 and a 14.7% maximum drawdown in 2005–2026 at two basis points per side and 0.60% borrow. Moving the short window’s start from session three to four raised the 2015–2026 Sharpe from 0.983 to 1.003.

## Research value

1 + 2 + 1 + 0 — The proposed and reported short entries use different session numbers, preventing a clean verdict on the timing change.

## Project evidence

- [Separating early-month Treasury supply from month-end demand](../cases/study-treasury-flow-cycle.md)

## Related techniques

- [Separating early-month Treasury supply from month-end demand](../techniques/signals/treasury-flow-cycle.md)

## Sources

- [Anticipated and Repeated Shocks in Liquid Markets](https://doi.org/10.1093/rfs/hht034)
