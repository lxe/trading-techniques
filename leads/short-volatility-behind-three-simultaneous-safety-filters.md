# Short volatility behind three simultaneous safety filters

**Lead S5330**

A steeply upward volatility curve, low sector stress and an equity uptrend may help avoid the largest losses on short volatility.

## Proposed rule

Require VIX divided by three-month VIX below 0.85 or 0.90, unrestricted exposure under a sector correlation filter and SPY above its 200-session moving average. Test long SVXY separately from short VIXM and VXX.

## Comparison

Check maximum drawdown around abrupt volatility jumps and compare performance with the portfolio contribution needed at each observed correlation.

## Recorded result

Drawdowns still reached 41% to 65% in the stressed episodes. SVXY scored 0.38 Sharpe against a reported diversification hurdle of 0.51. Both short-fund implementations struggled.

## Research value

1 + 2 + 1 + 1 — Multiple calm-market conditions left a large exposure to sudden volatility jumps.

## Related techniques

- [Volatility exposure after a spike begins to subside](../techniques/signals/volatility-cooling-filter.md)

## Related leads

- [Selling volatility in an upward-sloping futures curve](selling-volatility-in-an-upward-sloping-futures-curve.md)
- [Conditional short-volatility exposure](conditional-short-volatility-exposure.md)

## Sources

- Timing Short Volatility: Beyond VIX Curve Momentum · `src-3f5b791114f2`
