# Adding calendar strategies without displacing the core

**Lead S1577**

Portfolio netting may permit tactical fund trades without reducing the primary allocation.

## Proposed rule

Compare an equity month-end reversal basket of SPY, QQQ, EFA and EEM with an IEF and TLT calendar basket and their combination. Test funding solely from idle Treasury bills versus netting positions under a 95.5% gross cap.

## Comparison

Check the cap after share rounding, identical volatility floors and complete doubled-cost controls. Invalidate results if these feasibility checks fail.

## Recorded result

The original overlay comparison was invalidated. All 48 checks exceeded the 95.5% gross ceiling after rounding. The controls also differed in volatility floors, active dates and turnover, and some doubled-cost comparisons were missing.

## Research value

3 + 3 + 2 + 1 — Post-rounding checks invalidate all 48 allocations even before addressing mismatched controls.

## Related techniques

- [Separating replacement value from reducing incumbent exposure](../techniques/portfolio/scaled-incumbent.md)
- [Computing funding trims on planned positions](../techniques/execution/projected-holdings.md)

## Related leads

- [Month-end reversal sizing and stock concentration](month-end-reversal-sizing-and-stock-concentration.md)
- [Independent replay of a netted calendar allocation](independent-replay-of-a-netted-calendar-allocation.md)
- [Two-sided Treasury calendar flow](two-sided-treasury-calendar-flow.md)
