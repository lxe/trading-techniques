# Breakout bands by time of day

A time-of-day breakout tests whether a move is unusually large for that point in a trading session. A move that would be exceptional minutes after the open can be routine by midafternoon. Compute each checkpoint’s threshold using the same exchange-local time on earlier days.

## Building the band

Let P be the last completed price available at the checkpoint and O the regular-session opening price. For each earlier eligible session store |P / O − 1|. Use an average of the last 10-, 14- and 20-observation means. These overlapping windows deliberately weight recent sessions more heavily. Require twenty valid earlier observations. Skip sessions that closed before the checkpoint, and add the current observation only after scoring it.

    upper = max(O, comparable prior close) × (1 + mean move)
    lower = min(O, comparable prior close) × (1 − mean move)
    volume-weighted price = sum(trade price × size) / sum(size)

Start the volume calculation at the regular-session open. If using bars, accumulate each bar's volume times its own volume-weighted price. A close-price approximation is a different input. Reject zero total volume or an incomplete opening interval.

## Two decisions at 11:00

Suppose yesterday’s close was 100 and today’s open was 102. At 11:00 the historical means of absolute movement from the open for three prespecified windows are 0.8%, 1% and 1.2%. Averaging them gives 1%. The upper band is 102 × 1.01 = 103.02 and the lower band is 100 × 0.99 = 99. A last observed price of 103.10 clears the upper band. If volume-weighted average price is 103.15, the second condition still blocks the entry.

In a fixture, lower the volume-weighted average to 103.05 while keeping the last trade unchanged. The entry now qualifies, so the order should carry the checkpoint timestamp and wait for an executable price. Then change only a later afternoon bar. Neither the band nor the decision should change. Finally remove the opening observation. Using the first available price at 10:00 as a substitute would silently change the baseline for every checkpoint that day.

For a minimal test, enter long above both the upper band and the volume-weighted price, or short below both the lower band and the volume-weighted price. Use the first qualifying checkpoint while flat, trade one unit on the next executable quote and flatten five minutes before the scheduled close. A checkpoint missed after restart should be logged as missed.

Log the history length, band, current price and cumulative price-volume at each decision. Compare a band-only control with the combined rule on delayed quotes, and test a restart before the first eligible checkpoint.

## Research value

1 + 1 + 1 + 1 — Sampling time and reentry rules determine whether two breakout tests are comparable.

## Project evidence

- [Intraday bands and lagged volatility threshold](../../cases/breakout.md)
- [Two intraday strategies competing for capital](../../cases/capacity.md)

## Related techniques

- [Rebuilding rolling indicators and pending risk state](../simulation/restart-state.md)
- [Conditioning new entries on the overnight gap](../signals/gap-alignment.md)
- [Building session statistics with prefix arrays](../simulation/cumulative-minute-features.md)
- [Measuring breakout participation against the same clock interval](../signals/clock-relative-volume.md)
- [Testing whether a second index confirms a breakout](../signals/peer-confirmation.md)
- [Separating signal sampling times from execution latency](../validation/decision-clock-shifts.md)
