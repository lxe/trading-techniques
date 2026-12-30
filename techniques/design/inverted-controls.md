# Testing direction with inverted and delayed signals

Test the predicted direction by reversing entry side at the same times and absolute sizes. For the first comparison freeze exit times as well. Record events where borrow, cash or execution rules prevent one side from trading. In a second replay let the reversed position follow its own stops and capital limits. The two comparisons isolate the forecast and the implementable strategy respectively.

## Cost of crossing the spread

A signal buys a breakout at the next eligible minute, exits at the close and skips the trade when spreads are wide. Construct the inverse using the same trigger and quantity magnitude. Apply the executable sell side on entry, the buy side on exit and any short-specific constraints. Save a separate list of dates on which only one direction could trade.

If both directions lose after costs, inspect the signed gross returns before dropping the signal. A three-basis-point gross move paired with four basis points of total friction produces a loss even in the correct direction. Compare common dates first, then restore asymmetric availability to evaluate the implementable rule.

With symmetric execution and no financing, the two gross dollar profits at the same reference prices should sum to zero. After trading costs their sum should equal the negative combined costs. A discrepancy can reveal an exit-clock difference or an inconsistent short sign. Retain the unmatched trade list when reintroducing financing.

## Research value

1 + 2 + 0 + 1 — A reversed rule is cheap to build and often reveals a direction-independent cost.

## Project evidence

- [Funding intraday trades with idle cash](../../cases/sweep.md)
- [Cross-sectional perpetual futures momentum](../../cases/crypto.md)
- [Options expiration drift](../../cases/calendar.md)

## Related techniques

- [Separating a signal from passive exposure](../design/matched-controls.md)
- [Testing a new strategy in a shared account](../portfolio/marginal-contribution.md)
- [Switching inflation sensitivity with a market-based shock proxy](../signals/commodity-bond-beta.md)
- [Dealer Treasury inventory and settlement failures](../signals/dealer-inventory-congestion.md)
- [Separating industry leadership from follower reversal](../signals/industry-leader-diffusion.md)
