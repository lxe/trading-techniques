# Reversal of credit losses after hedging rate exposure

A rate-hedged credit reversal tests whether a large loss in corporate bonds recovers after removing their usual response to Treasury moves. Fit the ratio of credit–Treasury covariance to Treasury variance over sixty prior sessions. For each day, subtract that day’s lagged ratio times the Treasury return from the corporate bond return. Sum the last twenty-one residuals and divide by their trailing 126-session daily standard deviation times √21. Enter long credit against short Treasuries when the score drops below −1.5. Exit when the score reaches zero or after forty-two sessions.

## Calculating a causal residual series

For an explicit daily test, let c and g be aligned simple total returns for the credit and Treasury funds. Use the sixty sessions ending yesterday to fit today’s hedge ratio. For each day t save a single residual using that day's ratio. Do not refit historical residuals with the latest ratio.

    beta[t] = covariance(c, g over t−60 through t−1) / variance(g over those dates)
    residual[t] = c[t] − beta[t] × g[t]
    score[t] = sum(last 21 residuals) / (sample standard deviation of last 126 residuals × √21)

Use windows ending at the completed close t. Require full histories and positive denominators. A missing estimate cannot open a trade. For illustration, send both legs to the next open using the most recently estimated ratio and hold those quantities until the exit. After a time exit require the score to recover above −1.5 before rearming.

## Example exposure

Imagine a high-yield fund losing 3% while the Treasury fund gains 2% over the scoring period. If the estimated hedge ratio stays at 0.4 and the figures represent sums of daily returns, the residual is −3.8%. At 0.45% daily residual volatility the standardized loss is roughly −1.84. A portfolio allocating 60% to credit would short 24% in Treasuries and use 84% gross exposure. Updating the ratio each day requires computing each day’s residual separately before summation.

A regression hedge removes estimated linear co-movement. It leaves exposure to liquidity, default risk, changes in interest-rate sensitivity and the maturity composition of both funds. A prolonged credit deterioration can keep producing low scores after each time exit.

Compare with holding the spread continuously, trading the opposite sign and lagging the signal a year. Inspect the first eligible re-entry after a forced exit. Check whether volatility targeting or a gross cap determines the actual position during stress.

## Research value

2 + 1 + 1 + 1 — The residual depends on duration matching and synchronized credit prices.

## Method reference

- [Credit Spreads and Business Cycle Fluctuations](https://ideas.repec.org/a/aea/aecrev/v102y2012i4p1692-1720.html)
- [The Illiquidity of Corporate Bonds](https://ideas.repec.org/a/bla/jfinan/v66y2011i3p911-946.html)

## Project evidence

- [Reversal of credit losses after hedging rate exposure](../../cases/study-credit-residual-reversal.md)

## Related techniques

- [Separating a signal from passive exposure](../design/matched-controls.md)
- [Testing a new strategy in a shared account](../portfolio/marginal-contribution.md)
