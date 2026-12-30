# Euro futures across domestic and foreign hours

**Lead L080**

Currency order flow may reverse as trading shifts from Europe to the US.

## Proposed rule

Use one identified quarterly euro futures contract per session. Based on the previous minute’s close and lagged 60-day volatility, size to 4% annual risk. Short from 03:00 to 11:00 Eastern, reverse long until 16:00 and remain flat overnight.

## Comparison

Test each leg alone, delay execution one minute and compare with a volatility-matched passive long. Exclude cross-contract moves.

## Recorded result

Across 442 trading days and 874 trade legs, the euro session pair averaged +0.13 basis points gross but −1.13 net per leg. Its Sharpe ratio was −0.386 at baseline costs and −0.757 with doubled costs and a one-minute delay. Neither session worked alone.

## Research value

0 + 2 + 1 + 1 — Per-leg costs exceeded the small gross session effect even before extra delay, eliminating the need for finer timing searches.

## Project evidence

- [Measuring currency drift across regional trading hours](../cases/study-currency-session-segmentation.md)

## Related techniques

- [Measuring currency drift across regional trading hours](../techniques/signals/currency-session-segmentation.md)

## Sources

- [Intraday Patterns in FX Returns and Order Flow](https://econpapers.repec.org/article/wlyjmoncb/v_3a45_3ay_3a2013_3ai_3a5_3ap_3a953-965.htm)
