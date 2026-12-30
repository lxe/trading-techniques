# Aligning a funding benchmark with the simulation calendar

Compute a benchmark return over exactly the same intervals as the portfolio returns. A published annual yield, the return on a cash benchmark and the interest posted by a simulated broker are three different quantities. Keep the broker’s cash and borrowing ledger separate.

## Select the rate known at the interval start

For each quote retain series ID, units, observation date, vintage, effective time, publication and first usable time. Under an interval-start convention, restrict to versions available and effective by the opening cutoff. Keep the latest eligible version of each observation, then take the newest eligible observation date. A correction to an old date must not displace a newer observation.

Record age and the source of carried values. Set a maximum age and missing-rate policy before scoring. If no initial rate exists, either stop the benchmark calculation or identify the affected intervals as unscored and disclose the common comparison window. Never fill backward from a future release.

## Convert units and accrue

For a quote explicitly reported as 5.04 percent, the annual fraction is `r = 0.0504`. Define the yield convention before applying any of these illustrative conversions.

| Convention | Benchmark return |
|---|---|
| Simple annual rate, 252 equal sessions | `r / 252` per session |
| Simple annual rate, actual days over 365 | `r × elapsed_calendar_days / 365` |
| Effective annual rate, actual days over 365 | `(1 + r)^(elapsed_calendar_days / 365) − 1` |

A Friday-close to Monday-close interval counts as one session or three calendar days under these alternatives. A Monday release cannot change the rate selected on Friday. If the model resets within an interval, split at the reset times and compound the pieces.

Under the first convention the benchmark earns 0.0002, or 2 bp. A portfolio return of 0.0007 gives an arithmetic excess return of 0.0005. Test a holiday weekend, a late release and equivalent inputs tagged in percent and decimal units.

## Research value

1 + 2 + 0 + 0 — A revised benchmark or wrong rate conversion distorts years of excess returns.

## Method reference

- [FRED daily three-month Treasury yield](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS3MO)

## Project evidence

- [Aligning a funding benchmark with the simulation calendar](../../cases/study-point-in-time-rate.md)

## Related techniques

- [Testing history queries at the decision clock](../data/history-boundary.md)
- [Separating a signal from passive exposure](../design/matched-controls.md)
