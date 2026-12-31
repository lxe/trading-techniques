# Replacing a variable index allocation with quarterly stock picks

**Lead W103**

A long-only stock basket can replace an index fund without borrowing while the fund has a positive target. If that target falls to zero between ranking dates, the stocks may have to trade much more often than the ranking does.

## Proposed rule

At quarterly selection replace the smaller of the existing SPY target and 10%, 15%, 20% or 25% of equity with 30 selected stocks. Compare large companies ranked by repurchases, filing speed and low days to cover with mid-caps ranked by repurchases and days to cover. Keep residual exposure in SPY. Require its remaining weight to be nonnegative.

## Comparison

Compare immediate stock sales and repurchases whenever the index budget changes with waiting until the next quarterly selection to re-enter. Reverse the stock ranks and check unsettled cash independently. Match order clocks because daily stock orders may miss a late intraday index rebound.

## Recorded result

The selected stocks beat the lowest-ranked alternatives by 0.082 to 0.130 Sharpe at double costs. Both implementations still lost to the original portfolio. Following the moving target added 4,698 to 13,958 orders. Delaying re-entry left 10% to 20% of capital idle after defensive shifts.

## Research value

3 + 3 + 2 + 1 — The benchmark itself switched exposure repeatedly. A correct ranking and successful settlement checks could not make a quarterly replacement behave like that benchmark.

Reproducibility 1/2 — These are reported development Sharpe changes at double costs for immediate re-entry versus keeping SPY. Both endpoints are negative for each portfolio.

| Stock basket | Cash | Limited margin |
| --- | --- | --- |
| Large-cap | −0.223 to −0.146 | −0.175 to −0.110 |
| Mid-cap | −0.147 to −0.076 | −0.131 to −0.053 |

## Related techniques

- [Measuring the funding cost of transferring a hedged strategy](../techniques/portfolio/hedge-funding-transfer.md)

## Related leads

- [Quarterly timing risk in a hedged mid-cap stock portfolio](quarterly-timing-risk-in-a-hedged-mid-cap-stock-portfolio.md)
- [Combining stock ranks before or after selection](combining-stock-ranks-before-or-after-selection.md)
- [Choosing an index hedge over individual stock shorts](choosing-an-index-hedge-over-individual-stock-shorts.md)
