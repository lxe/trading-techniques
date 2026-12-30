# Filtering pullbacks by position within the daily range

A low position in today's range signals that a stock is trading near its session low. Measuring how far it has fallen from a recent high tests whether that weakness also represents a substantial pullback.

## Example using a 15:45 decision

Use only regular-session observations received by 15:45 exchange time. Skip sessions that end earlier. Calculate (latest price − session low) / (session high − session low). Give a flat range a neutral value of 0.5. For example, define the recent high as the highest high of five previous completed sessions and typical range as the mean high minus low over twenty previous sessions. Require positive typical range.

While flat, buy one unit at the next available quote if range position is below 0.20 and recent high minus price is at least twice the typical range. At each subsequent checkpoint exit on a range position above 0.80 or after three subsequent sessions, whichever comes first. Schedule the time exit relative to the actual close on a shortened day. Process each session once and preserve the entry date through restarts.

## Two identical range positions

Suppose the observed high, low and latest price at 15:45 are 105, 100 and 100.50. The price sits 10% of the way up the range. With a recent high of 110 and an average daily range of three computed through yesterday, the decline measures 9.50 / 3, or about 3.17 typical ranges. A rule requiring a range position below 20% and a decline of at least two ranges accepts both conditions.

Compare an otherwise similar observation with a high of 101, a low of 100 and a price of 100.10. It also has a range position of 10%, yet a recent high of 102 gives a decline of only 0.63 typical ranges. Only the first setup qualifies. Add a subsequent low of 99 to the first day after the checkpoint. Reconstructing the checkpoint from the final daily bar would move the earlier price to 25% of the range and incorrectly erase the signal.

Test flat ranges, new lows, stale prices and repeated callbacks on the same date. Compare the range filter alone with the depth filter included. Verify that elapsed days advance once per session and risk exits override the holding period.

## Research value

0 + 1 + 0 + 0 — The normalized close is simple once the flat-range case has a rule.

## Project evidence

- [Range position and the last trading sessions](../../cases/core.md)

## Related techniques

- [Testing history queries at the decision clock](../data/history-boundary.md)
- [Giving protective reductions priority over turnover rules](../execution/risk-cuts.md)
