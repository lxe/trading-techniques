# Testing a one-day volatility filter before a breakout

A short-horizon volatility filter asks whether to reduce intraday breakout exposure when options imply a quiet next session. Treat this as a hypothesis. The ratio of two volatility indices cannot establish how dealers are positioned.

## Inputs and timing

Use the one-day S&P 500 implied volatility index (VIX1D) and the longer-horizon VIX. Join their published closes by exchange session. Before the opening decision, require both observations from the preceding session to have arrived, with strictly positive values in volatility points. If either observation is absent, mark the filter unavailable. Record an explicit fallback such as retaining the original order size, and report those sessions separately.

Compute `ratio = VIX1D / VIX`. For one specification, halve new breakout risk when VIX is below 16 and the ratio is below 0.80. A close of 10.5 against 15 gives 0.70 and halves a proposed 100-share entry to 50. At 12 against 15 the ratio is exactly 0.80, so this strict comparison leaves the order unchanged. Use the unrounded measurements for the comparison. An outstanding 100-share position still requires a full 100-share exit.

## Separating horizon from participation

Compare unchanged sizing, half sizing and vetoed entries on the same eligible dates. Keep timing and execution costs fixed. Test adjacent ratios of 0.75 and 0.85. If a volume filter is also under consideration, first measure it separately. Jointly adding both could credit the index for weak trades removed by volume alone.

A nine-day index is a different exposure. When longer history is needed, compare it with the one-day index on overlapping dates before running a separate historical variant. Keep a source flag on every decision so that changing the input horizon cannot masquerade as a change in market behavior.

## Research value

1 + 2 + 1 + 1 — Substituting an index with a longer horizon silently changes the signal and the covered history.

## Method reference

- [Cboe one-day volatility history](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX1D_History.csv)
- [Cboe volatility history](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv)
- [Cboe nine-day volatility history](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX9D_History.csv)

## Project evidence

- [Short-horizon volatility and volume filters](../../cases/horizon-gate.md)

## Related techniques

- [Measuring breakout participation against the same clock interval](../signals/clock-relative-volume.md)
- [Counting decisions a rule actually changes](../design/intervention-counts.md)
- [Measuring the interaction between two portfolio changes](../optimization/factorial-interaction.md)
