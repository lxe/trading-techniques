# Currency-hedged international bond carry and trend

**Lead W013**

International bond yields may offer a second source of carry if currency movements can be removed from the comparison.

## Proposed rule

Use dollar-hedged BNDX and IAGG funds. Compare a 126-session trend rule, a carry condition based on international ten-year yields minus three-month rates and a combination of both. Measure returns above bills.

## Comparison

Compare each fund with holding it continuously. Separately check whether foreign government bond futures cover the same period before treating them as a cleaner implementation.

## Recorded result

The combined rule improved cash portfolio Sharpe by only 0.001 and deepened drawdown by 32 basis points. The proposed European futures feed began in March 2025, so it could not answer the separate 2015–2024 futures question.

## Research value

2 + 2 + 2 + 1 — The fund comparison was weak, and the missing futures history prevents extending that rejection to a different instrument.

Reproducibility 1/2 — These 2015–2024 standalone Sharpe ratios use the same bill reference. They permit a direct comparison of the individual timing rules with static holdings.

| Fund | Static | Trend | Carry |
| --- | --- | --- | --- |
| BNDX | 0.05 | 0.03 | −0.12 |
| IAGG | 0.11 | −0.20 | −0.02 |

## Related techniques

- [Checking data eligibility before a simulation starts](../techniques/data/data-eligibility-matrix.md)

## Related leads

- [Combining Treasury futures carry with bond trend signals](combining-treasury-futures-carry-with-bond-trend-signals.md)
- [Cash-relative bond fund rotation](cash-relative-bond-fund-rotation.md)

## Sources

- [Carry](https://doi.org/10.1016/j.jfineco.2017.11.002)
