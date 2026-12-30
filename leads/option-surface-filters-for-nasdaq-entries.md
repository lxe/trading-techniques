# Option-surface filters for Nasdaq entries

**Lead S4814**

Volatility level, asymmetry and tail prices may distinguish conditions favorable to intraday breakouts.

## Proposed rule

Using only available SPY option observations, test a volatility-level percentile of at least 20%, high skew, high tail pricing or a low variance risk premium as separate conditions on QQQ entries.

## Comparison

Compare with the unchanged 2018–24 breakout rule. Invert each eligibility condition, particularly the tail and variance-premium tests.

## Recorded result

From 2018 to 2024 the tail-price filter produced intraday Sharpe of 2.016 versus 2.172 for its inverse. The low variance-premium rule also lost to its inverse, 2.056 versus 2.137.

## Research value

1 + 2 + 1 + 1 — Both option filters lose to their inverses, giving a useful direction check despite unspecified thresholds.

## Related leads

- [Testing lagged option skew against equity returns](testing-lagged-option-skew-against-equity-returns.md)
- [Options-market conditions for intraday participation](options-market-conditions-for-intraday-participation.md)

## Sources

- [Cboe DataShop interval quotes for listed options](https://datashop.cboe.com/option-quote-intervals)
