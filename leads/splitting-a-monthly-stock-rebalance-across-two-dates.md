# Splitting a monthly stock rebalance across two dates

**Lead W099B**

Moving half of a stock portfolio to a second selection date might reduce dependence on a single month-end price. It also gives each half a different set of incumbents.

## Proposed rule

Compare a monthly rebalance on the first day with two equal allocations scheduled on calendar days 1 and 11. Apply the same holiday convention to both. Maintain separate holdings for each allocation, select ten leaders and allow incumbents to remain while ranked in the top twenty. Combine overlapping target shares before counting orders.

## Comparison

Measure distinct holdings, turnover and order count separately. Both halves still rebalance monthly, but a stock chosen on only one date receives half the weight. Check whether staggered selection improves years when the first schedule performed poorly.

## Recorded result

The split added roughly two thousand orders in each portfolio model. Annual growth fell by 0.94 and 1.08 percentage points respectively. Both models lost Sharpe in the earlier stress period. Removing 2020 from development left a 0.129 Sharpe loss in the cash model.

## Research value

2 + 3 + 2 + 1 — Two scheduled decisions altered both concentration and trading activity. Equal nominal turnover assumptions would have hidden those costs.

Reproducibility 1/2 — Compare the recorded changes relative to the single monthly schedule. Order counts do not measure the dollar volume traded.

| Configuration | Extra orders | Development Sharpe change at double costs | Earlier stress Sharpe change |
| --- | --- | --- | --- |
| Cash | 1982 | −0.107 | −0.079 |
| 1.4× margin | 2119 | −0.067 | −0.058 |

## Related techniques

- [Monthly rebalance sensitivity to exchange session offsets](../techniques/validation/monthly-session-offsets.md)

## Related leads

- [Quarterly timing risk in a hedged mid-cap stock portfolio](quarterly-timing-risk-in-a-hedged-mid-cap-stock-portfolio.md)
- [Stock retention and realized holding periods](stock-retention-and-realized-holding-periods.md)

## Sources

- [Timing luck and staggered portfolio rebalancing](https://allocatesmartly.com/category/taa-analysis/timing-luck-portfolio-tranching/)
