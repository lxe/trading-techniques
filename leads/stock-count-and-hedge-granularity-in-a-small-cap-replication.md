# Stock count and hedge granularity in a small-cap replication

**Lead S6037**

A smaller futures contract may permit a hedged small-cap ranking at lower simulated capital, but the benchmark constituents and stock holdings will differ.

## Proposed rule

Select 50 historical small-cap index constituents using net capital return and low days to cover. Exclude concurrent larger-index names. Use a three-tranche quarterly ladder with a short micro Russell 2000 futures hedge and round both stocks and contracts to whole units.

## Comparison

Freeze the 50-name test and a minimum Sharpe of 0.25. Compare equal-weight eligible stocks and inverted ranks with the same hedge. Treat alternative starting sizes and holding counts as diagnostics.

## Recorded result

The 498-session 2025–2026 test returned 5.63% annual growth with a 6.37% drawdown, yet missed its Sharpe hurdle by 0.016. A 75-name diagnostic reached 0.265. The original test remained rejected.

## Research value

2 + 3 + 2 + 1 — A nearby holding count crossed the acceptance line only after inspection, despite a large advantage over the original controls.

Reproducibility 1/2 — These reported Sharpe ratios use the same later window. Only the 50-name candidate was the required comparison.

| Portfolio | Sharpe |
| --- | --- |
| 50 selected | 0.234 |
| Equal-weight universe | −0.284 |
| Inverted ranking | −0.494 |
| 75 selected, diagnostic | 0.265 |

## Project evidence

- [Year-end checks missed overlapping membership dates](../cases/index-migrations.md)

## Related techniques

- [Testing a hedge under both gross and net exposure limits](../techniques/portfolio/paired-risk-limits.md)
- [Measuring the funding cost of transferring a hedged strategy](../techniques/portfolio/hedge-funding-transfer.md)
- [Detecting index membership collisions between annual snapshots](../techniques/data/index-migrations.md)
- [Testing account size with discrete positions](../techniques/portfolio/scale-ladder.md)

## Related leads

- [Choosing an index hedge over individual stock shorts](choosing-an-index-hedge-over-individual-stock-shorts.md)
- [Quarterly timing risk in a hedged mid-cap stock portfolio](quarterly-timing-risk-in-a-hedged-mid-cap-stock-portfolio.md)
- [Short interest measured in days of trading volume](short-interest-measured-in-days-of-trading-volume.md)
