# Separate entry and retention ranks

A retention band lets a current holding stay in the portfolio after its rank slips below the entry cutoff. For ten positions with a retention threshold of twenty, a holding ranked fifteenth can stay while an outsider at that rank would wait. The test is whether the trading costs saved exceed the returns forgone by delaying replacements.

## Selection order

At a scheduled rebalance, freeze the eligible universe and scores using completed observations. Confirm data coverage before treating an absent score as an exit. Exclude mandatory removals first. Rank from strongest to weakest with a stable security identifier as the final tie breaker.

    ordered = eligible names in rank order
    retained = held names among the first B entries of ordered
    selected = first K names of retained, still in rank order
    for name in ordered:
        if length(selected) == K: stop
        if name is not in selected: append name

Here K is the target count and B is the retention threshold, normally at least K. If eligible names run out, leave unused slots in reserve. For example, run this at month-end and trade equal-sized slots at the next open. Reconcile pending orders before repeating selection after a restart.

## The cost of a retained position

Imagine a portfolio with three slots and a retention threshold of rank six. Its incumbents now rank second, fifth and eighth. The second and fifth stay. The eighth leaves, and the highest-ranked eligible outsider takes the empty slot. The final ranks are one, two and five. Buying the top three outright would require selling the fifth-ranked incumbent and buying the third, an extra pair of transactions whose subsequent return difference can be measured directly.

Suppose the portfolio then shrinks to two slots while all three holdings remain inside the retention threshold. Sort eligible incumbents by the current score, break ties with a stable security identifier and truncate to two before scanning outsiders. Test the same input in several row orders and require identical output. Save the identities and next-period returns of candidates that lost a slot solely because of retention. Their performance measures the opportunity cost of avoiding those trades.

Test ties, a shrinking universe, a forced removal and a restart. Compare realized turnover, displaced entrants and net performance against a single cutoff using the same risk limits.

## Research value

1 + 2 + 0 + 1 — A retention band reduces turnover across many ranked portfolios.

## Project evidence

- [Market residual ranking and a second factor](../../cases/ranking.md)

## Related techniques

- [Ranking smooth market-adjusted trends](../signals/residual-trend.md)
- [Inverse volatility weights with a position ceiling](../portfolio/capped-weights.md)
- [Ranking stocks by the frequency of overnight gains that reverse](../signals/overnight-reversal-frequency.md)
