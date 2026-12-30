# Isolating daily history changes during a minute-feed migration

A simulator may read yesterday's daily bar for its volatility estimate and today's minutes for its entry signal. Replacing both inputs in one import can make a daily-history change look like an intraday feed problem. Introduce an independent switch for the daily series.

## Construct comparable daily bars

For each session use the first eligible trade open, the maximum reported high, the minimum reported low and the last eligible trade close through the scheduled close. Sum observed volume when coverage is adequate. Keep the first and last trade times, missing intervals and whether opening or closing auctions are included. A regular-session reconstruction can differ in scope from an official daily bar.

Respect shortened sessions. With minute-end labels starting at 09:31, a 13:00 close uses zero-based index 209. A padded afternoon column must never set the day's closing mark. Apply the same corporate-action convention to both histories. Make each aggregate available to daily indicators only when the session is complete and the bar would have been delivered.

## Run three controlled comparisons

| Run | Minute source | Completed daily history |
|---|---|---|
| A | Original | Original |
| B | Replacement | Original |
| C | Replacement | Reconstructed from replacement minutes |

Compare A with B to measure the minute substitution under fixed daily inputs. Compare B with C to isolate the daily substitution conditional on the replacement minutes. A fourth run pairing original minutes with reconstructed history can expose interactions. Cover the entire warmup period and start each run with fresh indicator state.

For an illustrative 1% breakout above the previous close, a daily close of 100 sets a threshold of 101. A reconstructed close of 100.10 sets 101.101. A current price of 101.05 triggers only the first rule despite identical current minutes. Log the first changed indicator and threshold before considering later differences in positions or cash.

## Research value

1 + 2 + 0 + 0 — A simultaneous change to daily and minute data obscures which input moved the next order.

## Project evidence

- [Independent daily consolidation switch](../../cases/cloud-daily-series-substitution.md)

## Related techniques

- [Combining venue trade bars with unknown trade order](../cloud/venue-trade-bars.md)
- [Testing history queries at the decision clock](../data/history-boundary.md)
- [Measuring the interaction between two portfolio changes](../optimization/factorial-interaction.md)
