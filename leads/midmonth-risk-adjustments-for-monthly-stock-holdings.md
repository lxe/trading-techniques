# Midmonth risk adjustments for monthly stock holdings

**Lead L163**

A portfolio selected monthly may need to react to changing market conditions between selection dates.

## Proposed rule

Keep the selected names. Below the 200-day SPY average or during a crash, target 25% scale. Otherwise multiply the capped ratio of 14% to annualized 20-day equity volatility by 0.25 plus 0.75 times the macro risk allowance. Rebalance for changes of at least 25 percentage points or an immediate crash cut.

## Comparison

Compare with the existing crash-only adjustment after doubling and tripling costs.

## Recorded result

Changing exposure during the month left 2015–2024 portfolio Sharpe almost unchanged at 2.682 versus 2.681. At triple costs it fell from 2.2605 to 2.2500, weakening the case for the extra rebalancing.

## Research value

0 + 1 + 1 + 1 — The cost response identifies the price of resizing stocks between monthly selections without changing the holdings list.

Reproducibility 1/2 — The project’s 2015–2024 development runs report these portfolio Sharpe ratios at ordinary, double and triple trading costs. Compare each row with the control in the same column. The daily returns are unavailable.

| Variant | 1× | 2× | 3× |
|---|---:|---:|---:|
| Unchanged portfolio | 2.6810 | 2.4729 | 2.2605 |
| Midmonth adjustment | 2.6818 | 2.4696 | 2.2500 |

## Related leads

- [Weekly volatility limits on monthly stock positions](weekly-volatility-limits-on-monthly-stock-positions.md)
- [Adjusting stock exposure between monthly selections](adjusting-stock-exposure-between-monthly-selections.md)
- [Cutting stock exposure between scheduled rebalances](cutting-stock-exposure-between-scheduled-rebalances.md)
