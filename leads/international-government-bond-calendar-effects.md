# International government bond calendar effects

**Lead S1423**

Foreign issuance calendars may create flow patterns distinct from domestic Treasury trading.

## Proposed rule

Evaluate early-month supply and month-end duration demand using BNDX, BWX, IGOV, EMB and EMLC. For the currency-hedged BNDX series, remove its estimated IEF exposure and repeat the calendar test on the residual.

## Comparison

Compare correlation with US Treasury timing against a 0.35 absolute limit. Reject apparent diversification that disappears after stripping US rates.

## Recorded result

The hedged international bond fund scored 0.717 Sharpe at one basis point, but its correlation of 0.74 with US Treasury timing exceeded the 0.35 limit. Removing IEF exposure eliminated the separate calendar effect.

## Research value

2 + 3 + 1 + 1 — Removing domestic duration eliminates a seemingly independent foreign bond calendar effect.

## Related techniques

- [Separating early-month Treasury supply from month-end demand](../techniques/signals/treasury-flow-cycle.md)

## Related leads

- [Month-end duration demand across bond funds](month-end-duration-demand-across-bond-funds.md)
- [Adding emerging-market debt to a month-end income basket](adding-emerging-market-debt-to-a-month-end-income-basket.md)

## Sources

- [Predictable End-of-Month Treasury Returns](https://rodneywhitecenter.wharton.upenn.edu/wp-content/uploads/2019/12/17-19.Schwarz.pdf)
