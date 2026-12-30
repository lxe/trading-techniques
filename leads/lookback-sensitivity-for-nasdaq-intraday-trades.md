# Lookback sensitivity for Nasdaq intraday trades

**Lead L181C**

The recent history used to calibrate an intraday signal may react too slowly or too quickly to a regime change.

## Proposed rule

Recompute the QQQ signal with 10, 20 and 30 sessions of memory while holding the checkpoint schedule fixed.

## Comparison

Use a common warm-up across windows. Check whether the same trades change direction or simply change size.

## Evidence limitation

The research summary reports a 0.042 decline in development Sharpe for the memory experiment. It does not break the loss down by window.

## Research value

0 + 1 + 0 + 0 — A combined memory-test loss cannot distinguish the three Nasdaq lookbacks.

Reproducibility 1/2 — The project’s 2015–2024 development runs report these portfolio Sharpe ratios at ordinary, double and triple trading costs. Compare each row with the control in the same column. The daily returns are unavailable.

| Variant | 1× | 2× | 3× |
|---|---:|---:|---:|
| Unchanged portfolio | 2.7215 | 2.5103 | 2.2924 |
| Combined memory test | 2.6794 | 2.4670 | 2.2437 |
