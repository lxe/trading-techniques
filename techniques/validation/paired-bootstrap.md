# Paired block intervals for incremental performance

Estimate uncertainty in the performance difference between two strategies exposed to the same market history. Use a single sequence of sampled dates for both accounts and the benchmark so a rebound in one series always lines up with that same rebound in the other.

## Build aligned blocks

Choose a common calendar and units for net fractional returns and the per-interval funding rate. Keep valid flat days. Investigate missing observations before sampling. Dropping an internal gap can accidentally treat separated dates as adjacent. Restrict eligible blocks to contiguous observed sessions.

For an uninterrupted history of n sessions and fixed block length L between 1 and n, draw starts uniformly with replacement from 0 through n − L inclusive. Append each run of L consecutive indices until at least n indices are available, then truncate to n. For n = 252 and L = 20, retain twelve full blocks and twelve sessions of a thirteenth.

## Score the paired draw

For each sampled index vector I, calculate the chosen metric separately and store the difference. For an annualized Sharpe comparison, one convention uses

```text
x = candidate[I] − funding[I]
y = baseline[I] − funding[I]
difference = sqrt(sessions_per_year) × (mean(x)/sample_sd(x) − mean(y)/sample_sd(y))
```

A zero standard deviation makes that draw undefined. Report the count and avoid presenting an interval if undefined draws are material. Computing the Sharpe of x minus y as a single return stream measures a hedged portfolio instead.

Report the original paired difference and empirical quantiles across valid draws. An illustrative configuration uses 3,000 draws, seed 42 and 2.5th and 97.5th percentiles. Repeat with longer blocks. Identical nonconstant input columns must yield zero differences wherever defined. A growth interval above zero can coexist with a Sharpe interval crossing zero. Interpret each metric against its own null value.

## Research value

1 + 2 + 0 + 1 — Shared sampling preserves dependence between the candidate and its control.

## Project evidence

- [Overnight shock continuation](../../cases/overnight.md)
- [Options expiration drift](../../cases/calendar.md)

## Related techniques

- [Separating a signal from passive exposure](../design/matched-controls.md)
- [Joint block sampling for portfolio stress](../validation/joint-paths.md)
- [Resampling contiguous blocks of realized portfolio returns](../validation/realized-return-blocks.md)
- [Ranking settings by paired growth and asymmetric risk penalties](../optimization/stress-fitness.md)
- [Testing a selected result against the best chance improvement](../optimization/selection-maxima.md)
- [Accelerating block resampling with session multiplicities](../optimization/block-multiplicities.md)
