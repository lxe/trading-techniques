# Extending bond carry to ultra-long Treasury contracts

**Lead S5604**

The longest Treasury contract may sharpen a financing signal only when the next delivery trades often enough.

## Proposed rule

Replace the ordinary long-bond futures pair with the first two ultra-long maturities. Combine carry with trend and implement the signal on TLT. Flag thin deferred quotes before building daily scores.

## Comparison

Compare the original long-bond signal on common dates. Report availability across the full calendar so removing stale observations cannot hide a coverage gap.

## Recorded result

The second ultra-long contract was flagged illiquid on 2,563 of 4,320 dates. Standalone Sharpe was −0.11 and the TLT version scored −0.09. Portfolio Sharpe fell 0.040 to 0.050 at doubled costs.

## Research value

1 + 2 + 1 + 1 — A missing liquid second leg blocks a credible comparison even when the front contract trades.

## Related techniques

- [Checking data eligibility before a simulation starts](../techniques/data/data-eligibility-matrix.md)

## Related leads

- [Treasury curve profits concentrated on quarterly roll dates](treasury-curve-profits-concentrated-on-quarterly-roll-dates.md)
- [Combining Treasury futures carry with bond trend signals](combining-treasury-futures-carry-with-bond-trend-signals.md)
- [Increasing bond carry within a fixed reserve budget](increasing-bond-carry-within-a-fixed-reserve-budget.md)

## Sources

- [CME Group Micro Ultra US Treasury Bond futures volume](https://www.cmegroup.com/markets/interest-rates/cme-micro-treasury/micro-ultra-us-treasury-bond.volume.html)
- [Understanding Treasury Futures](https://www.cmegroup.com/content/dam/cmegroup/markets/interest-rates/files/understanding-treasury-futures.pdf)
