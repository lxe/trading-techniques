# Ranking settings by paired growth and asymmetric risk penalties

Rank candidates by growth relative to the incumbent under ordinary and stressed execution. This example uses one minute of delay and one basis point of cost for the first run, then two minutes and two basis points for the second.

For each date and execution model subtract the incumbent’s log return from the candidate’s log return. Multiply each series mean by 252 to obtain G and S. Average the paired daily differences across models, take the mean within each calendar year, multiply by 252 and take the lower quartile across years as Q.

Under ordinary execution subtract the incumbent from the candidate for annualized volatility V, maximum drawdown magnitude D, average daily loss on the worst 5% of days T and annual one-way turnover U. Use positive loss magnitudes and decimal returns. Write `pos(x) = max(x, 0)`.

    reward = 0.35 G + 0.35 S + 0.30 Q
    penalty = pos(V) + 0.5 pos(D) + 10 pos(T) + 0.00005 pos(U)
    score = reward − penalty

If annual log growth rises by 0.012 and 0.008 and the paired lower quartile is 0.002, weights of 35%, 35% and 30% give 0.0076. An extra 0.0002 of daily tail loss charged tenfold consumes 0.002. Twenty extra turns at 0.00005 consume 0.001 more. With no other deterioration the score is 0.0046.

## Checking units and signs

A risk penalty expressed in daily fractions can dominate an annual growth term. Inserting basis points directly into this calculation multiplies a term by ten thousand. Even a positive score can hide a failed risk limit.

Run the incumbent against itself and require zero. Construct a worse drawdown and a better one of equal size and verify only the deterioration costs points. Persist every component, including the year quantile, so the scalar can be independently reconstructed.

## Research value

1 + 2 + 1 + 1 — Asymmetric penalties make the trade between growth and extra risk explicit.

## Project evidence

- [Overlay fitness components](../../cases/optimizer-score.md)

## Related techniques

- [Scoring insurance separately from growth](../validation/risk-objective.md)
- [Paired block intervals for incremental performance](../validation/paired-bootstrap.md)
- [Precomputing a cheap overlay for candidate generation](../optimization/overlay-screen.md)
- [Genetic search, uniform sampling and the cost of screening out candidates](../../guides/optimizer.md)
