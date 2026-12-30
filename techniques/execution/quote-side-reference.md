# Selecting a fill reference for normal, locked and missing quotes

A crossing model prices a market buy at the displayed ask and a market sale at the bid. Select the quote at the order’s eligible execution time, then add adverse slippage. Store the timestamp and sequence of the selected observation so that a replay can reconstruct exactly which quote was visible.

For a simulated order eligible at time `t`, take the latest quote delivered by that point in the event stream. Check each side’s age against the declared maximum and reject nonfinite or nonpositive prices. If a quote and order share a timestamp, use their event sequence. A quote delivered later cannot supply a price retroactively.

| Available book | Reference before slippage |
|---|---|
| Fresh bid below ask | Ask for a buy, bid for a sale |
| Fresh bid equal to ask | The common price for either side |
| Bid above ask, stale or missing side | Apply the declared invalid-quote policy |

A waiting policy keeps the order pending until the next eligible quote or its expiry. A rejection ends it without a fill. A trade-price approximation needs its own age limit and a flag that survives into cost attribution.

## Locked and crossed examples

Suppose the most recent trade is $100.05 while both displayed sides are $100.00. With $0.01 of additional adverse adjustment, a buy fills at $100.01 and a sale at $99.99. Changing only the last trade should leave both results unchanged. A bid of $100.02 against an ask of $99.98 is crossed and must enter the invalid-quote branch.

Repeat the examples at the freshness limit and just beyond it. A locked quote establishes a price under this model, with available size requiring a separate assumption. Count fallback fills by venue and time so that a synthetic zero spread cannot masquerade as displayed liquidity.

## Research value

0 + 2 + 0 + 1 — Using the midpoint as the executable price silently subsidizes every trade.

## Project evidence

- [Selecting a fill reference for normal, locked and missing quotes](../../cases/study-quote-side-reference.md)

## Related techniques

- [Testing that later prices cannot change submitted orders](../simulation/fill-perturbation.md)
- [Separating spread, slippage and borrow](../execution/cost-ladder.md)
