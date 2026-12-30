# Volatility sizing for closing-range reversals

**Lead L178A**

A reversal near the bottom of a wide range can have more dollar risk than one in a quiet session.

## Proposed rule

Keep the entry rule based on the close’s location between low and high. Vary position size with recent volatility. Specify the lookback and cap before testing because the reported result omits them.

## Comparison

Match overall risk to the original rule and separate changes in trade size from changes in entry count.

## Recorded result

Development Sharpe changed by −0.001.

## Research value

0 + 1 + 0 + 1 — A nearly flat sizing result omits both the volatility horizon and the cap.
