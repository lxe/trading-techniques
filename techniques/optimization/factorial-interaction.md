# Measuring the interaction between two portfolio changes

To find out whether one change depends on another, run four versions of the portfolio on the same dates under the same funding rule. Let M be the metric, A and B the two switches, and 0 the unchanged strategy.

    interaction = M(A+B) − M(A) − M(B) + M(0)
    additive prediction = M(A) + M(B) − M(0)

At doubled costs a baseline Sharpe ratio of 2.4729 rose to 2.4923 with one overlay and 2.4913 with a position-sizing change. The joint value was 2.5131. The additive prediction is 2.5107, leaving a 0.0024 interaction. That small residual alone gives little reason to create a special combined rule.

## Diagnosing a nonzero interaction

When the two arms share a capital ceiling, one can displace the other. The residual can also arise from changes in the variance denominator even with additive daily returns.

Diff resolved configurations to confirm exactly two toggles. Compute the same contrast for daily profit, turnover, skipped trades and binding limits. A large return interaction with no joint exposure deserves an accounting review before further optimization.

## Research value

0 + 2 + 0 + 1 — Four runs can isolate whether two changes help individually or only in combination.

## Project evidence

- [Joint overlay and sizing sweep](../../cases/optimizer-factor.md)

## Related techniques

- [Separating a signal from passive exposure](../design/matched-controls.md)
- [Testing a new strategy in a shared account](../portfolio/marginal-contribution.md)
- [Testing a boundary winner against removal and excess exposure](../design/endpoint-falsifiers.md)
- [Executing a complete candidate and cost matrix](../optimization/sweep-matrix.md)
- [Genetic search, uniform sampling and the cost of screening out candidates](../../guides/optimizer.md)
