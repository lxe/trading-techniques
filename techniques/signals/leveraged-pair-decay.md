# Path dependence in opposing leveraged funds

A pair of funds targeting opposite multiples of the same daily return may both lose value over a sufficiently volatile round trip. The research question is whether shorting both captures enough of this compounding effect to cover borrowing, execution and the risk that one side grows much faster than the other. Initialize equal dollar liabilities. Track each leg through its own observed returns and compute imbalance as the absolute difference in liability values divided by their sum. Reset on a scheduled date or when that ratio exceeds a fixed tolerance.

## A round trip with ideal daily resets

Suppose an index gains 10% then loses 9.0909%, returning to its starting level. Ignoring costs, an ideal positive triple fund starting at 100 ends near 94.55 after first reaching 130. The negative triple fund falls to 70 and ends near 89.09. A fixed one-share short of each gains about 16.36. After the first day, however, imbalance was 60 / 200 = 30%. A 20% tolerance would have signaled a rebalance. Its actual contribution depends on when that trade fills.

## Replaying the liabilities

For illustration, mark each short at the close as absolute shares times the current price. If imbalance exceeds 20%, or this is the tenth session of a month, restore each leg to a 10% short weight at the next open. Leave share counts unchanged between fills except for corporate actions. Use actual fund quotes and separately account for distributions owed to lenders. If either fund cannot be borrowed, record the rejected pair and simulate any existing recall explicitly.

Accrue fees for each leg using its marked value, annual borrow rate and elapsed calendar days divided by the lender's day-count basis. Keep the interest earned on collateral separate. Both funds’ internal resets occur independently of the investor’s orders.

A persistent trend can compound one liability faster than the other declines. Assuming the same dollar weights every day silently introduces trades, while never adjusting can leave substantial net market risk. Deducting borrow once on the initial pair understates charges when liabilities grow.

Replay a steady trend, alternating moves and a sudden gap. Track peak gross, net sensitivity, borrow by leg and cash collateral. Compare the same pair held long and a version with delayed trend filters. Report the effect of removing the strongest months.

## Research value

1 + 2 + 1 + 1 — Daily resetting makes endpoint multiples unreliable for a paired position.

## Method reference

- [The pricing and performance of leveraged exchange-traded funds](https://ideas.repec.org/a/eee/jbfina/v35y2011i4p966-977.html)

## Project evidence

- [Path dependence in opposing leveraged funds](../../cases/study-leveraged-pair-decay.md)

## Related techniques

- [Separating spread, slippage and borrow](../execution/cost-ladder.md)
- [Tracing repeated use of a risk multiplier](../portfolio/risk-stacking.md)
