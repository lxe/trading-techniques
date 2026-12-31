# ETF share creation and redemption as a return signal

**Lead S5806**

A fund’s assets can grow because its holdings appreciate or because it issues new shares. Changes in shares outstanding isolate the second mechanism once splits have been accounted for.

## Proposed rule

Lag the published share count by two trading sessions. Subtract the log share count 5, 21, 63 or 126 sessions earlier from the log of that lagged value. Rank funds by the change for a continuation test and reverse the ranking for a reversal test. Exclude missing or nonpositive counts.

## Comparison

Run both directions over nine bond funds, eight equity funds and the combined universe of seventeen. The three universes, four horizons and two directions give 24 comparisons. Hold the portfolio construction and cost assumptions fixed.

## Recorded result

All 24 comparisons reduced portfolio Sharpe at twice the assumed costs. Relative to the baseline the changes ranged from −0.384 to −0.078 for reversal and −0.413 to −0.103 for continuation. This test traded the funds. It did not measure price pressure on the individual bonds delivered in creation and redemption baskets.

## Research value

1 + 2 + 1 + 1 — Share-count changes offer a direct fund-level measure of flows. They cannot identify which underlying securities entered or left a fund.

## Related leads

- [Trading bond ETF discounts at the next open](trading-bond-etf-discounts-at-the-next-open.md)

## Related techniques

- [Reconstructing ex-date distributions in a raw-price simulation](../techniques/data/raw-action-accounting.md)
- [Validating each input before caching a daily curve signal](../techniques/data/multistream-readiness.md)

## Sources

- [Bond ETF Baskets: Creation and Redemption Price Pressure](https://alphaarchitect.com/bond-etf-baskets/)
