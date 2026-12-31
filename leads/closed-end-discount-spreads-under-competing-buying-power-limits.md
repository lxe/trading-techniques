# Closed-end discount spreads under competing buying-power limits

**Lead L242B**

A long-short spread can have little market exposure and still consume the collateral needed by another strategy.

## Proposed rule

Compare fund prices with matched net asset values on a consistent share basis. Within sector groups buy relatively discounted funds and short expensive peers. Test moving halfway to target outside a two-percentage-point tolerance. Use prior volume at the next opening trade.

## Comparison

Stress both legs under a common gross cap. Count intraday orders constrained by the spread. Trigger a defensive state while holding both sides and verify that the system does not continue to open shorts when offsetting purchases are blocked.

## Recorded result

The 12-fund isolated spread scored 1.05 development Sharpe at double costs. Initial portfolio integration left shorts exposed in stressed markets. In a revised 11-fund test, constrained intraday days rose from 543 to 615. A broader standalone simulation used different financing and cannot resolve that conflict.

## Research value

3 + 3 + 2 + 1 — Dollar neutrality concealed both collateral competition and a one-sided order veto that increased drawdown.

Reproducibility 1/2 — The initial integration report gives these drawdown magnitudes for a blocked-long scenario. They illustrate a defect, not estimates for the repaired trading rule.

| Initial integration state | Drawdown magnitude |
| --- | --- |
| Reference | 5.73% |
| Asymmetric order block | 10.65% |

## Related techniques

- [Isolating the value of liquid reserves](../techniques/portfolio/cash-funding.md)

## Related leads

- [Year-round closed-end fund discounts after replacing estimated asset values](year-round-closed-end-fund-discounts-after-replacing-estimated-asset-values.md)
- [Closed-end fund discounts during the December rebound](closed-end-fund-discounts-during-the-december-rebound.md)
- [Financing with restricted short-sale proceeds](financing-with-restricted-short-sale-proceeds.md)

## Sources

- [CEF Connect closed-end fund pricing history API](https://www.cefconnect.com/api/v3/pricinghistory/)
