# Peer-index confirmation and checkpoint trailing stops

**Lead L004**

Broad participation may distinguish persistent index moves from isolated breakouts.

## Proposed rule

At each half-hour SPY decision require QQQ above its session VWAP for longs or below for shorts. Also test a 0.10% tolerance on peer returns from the open. After 0.75, 1 or 1.25 daily volatility units of favorable movement, lock breakeven or trail the best checkpoint by 0.50 or 0.75 units.

## Comparison

Test confirmation and stops separately. Never block exits for lack of confirmation.

## Recorded result

SPY and QQQ already agreed on 98.6% of breakouts. The additional check changed Sharpe by only 0.00–0.01.

## Research value

1 + 3 + 1 + 1 — Counting disagreements can rule out a redundant confirmation filter before tuning it. The indexes already agreed 98.6% of the time.

## Project evidence

- [Testing whether a second index confirms a breakout](../cases/study-peer-confirmation.md)

## Related techniques

- [Testing whether a second index confirms a breakout](../techniques/signals/peer-confirmation.md)
