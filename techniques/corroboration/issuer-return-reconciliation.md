# Checking a simulated track record against issuer return sheets

Issuer return sheets provide a reference calculation for checking the units, reporting windows and aggregation used in a backtest comparison. First reproduce the issuer's own published figures. Then compare the simulation over exactly the same completed months.

## Reconstruct the published windows

Pin the workbook version and endpoint, share class, currency, distribution convention and stated fee basis. Distinguish a fund return from a benchmark column copied into the same sheet. Convert percentage cells to decimal returns only once. Check for duplicate months, partial inception months and missing observations before computing any statistic.

For a complete window of n monthly observations, multiply the monthly wealth factors. Use the issuer's convention for short periods. For a multiyear annualized return under monthly compounding, use the following calculation.

```text
growth_factor = product(1 + monthly_return)
annualized_return = growth_factor ** (12 / n) − 1
```

Reconcile 12, 36 and 60 months against the issuer's summary cells. A single matching year may miss a one-column shift in the earlier history. Set tolerance from the precision of the inputs and displayed summary. Do not subtract expenses a second time from an already net series.

## Put the simulation on the same clock

Compound daily account returns within each calendar month, including flat sessions and excluding external deposits. Align complete months separately for each share class. For example, a June launch partway through the month first qualifies in July. Report both the common window and the number of observations. Month-end drawdowns cannot resolve losses and recoveries within a month.

One comparison reconciled five published return series across three horizons. The simulation trailed all three funds and the trend index over the final year but exceeded two funds over five years. Different mandates, shared management and historical strategy selection restrict what such rankings establish. Record the peer inclusion rule and inaccessible histories before interpreting a favorable rank.

## Research value

1 + 2 + 1 + 1 — Recompounding published windows catches unit errors before a short or survivor-selected peer sample shapes a ranking.

## Method reference

- [AQR Style Premia track record](https://funds.aqr.com/-/media/Files/Fund-Documents/TrackRecords/SPAF.xls)
- [AQR Managed Futures track record](https://funds.aqr.com/-/media/Files/Fund-Documents/TrackRecords/MFMFHV.xls)
- [AQR Diversifying Strategies track record](https://funds.aqr.com/-/media/Files/Fund-Documents/TrackRecords/DSFMF.xls)

## Project evidence

- [Recompounding public fund returns](../../cases/corroboration-issuer-return-reconciliation.md)

## Related techniques

- [Decoding cloud equity charts into session returns](../cloud/chart-session-map.md)
- [Scoring insurance separately from growth](../validation/risk-objective.md)
- [Separating a signal from passive exposure](../design/matched-controls.md)
