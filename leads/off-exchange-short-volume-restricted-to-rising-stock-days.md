# Off-exchange short volume restricted to rising stock days

**Lead L241B**

Short sales on positive days may identify selling into strength that unconditional short-volume averages obscure.

## Proposed rule

For each stock divide non-exempt off-exchange short volume by reported off-exchange volume. Retain observations only when the stock gained that day. Favor low averages over 63 to 252 sessions. Rank at quarter end and execute after report availability.

## Comparison

Compare unconditional ratios at identical horizons. Keep the rule fixed when moving from large to mid-cap stocks. Report a minimum count of rising days and flag names that fail it.

## Recorded result

The 126-session large-stock result improved from 0.43 to 0.60 Sharpe. A later test in a separate mid-cap universe returned −0.51 Sharpe with one of seven years positive. Different borrow assumptions also limit attribution.

## Research value

2 + 3 + 2 + 1 — A smooth response to lookback changes did not predict successful transfer across capitalization tiers.

Reproducibility 1/2 — These are standalone Sharpe ratios from the original large-stock screen. They check window sensitivity within one universe.

| Lookback in sessions | Sharpe |
| --- | --- |
| 63 | 0.60 |
| 126 | 0.60 |
| 189 | 0.74 |
| 252 | 0.56 |

## Related techniques

- [Distinguishing an empty selection from missing data](../techniques/data/universe-quorum.md)

## Related leads

- [Repurchases and net share retirement in stock selection](repurchases-and-net-share-retirement-in-stock-selection.md)
- [Filing speed relative to the reporting period](filing-speed-relative-to-the-reporting-period.md)
- [Short-exempt trading activity across reporting eras](short-exempt-trading-activity-across-reporting-eras.md)
- [Off-exchange volume share with split-consistent denominators](off-exchange-volume-share-with-split-consistent-denominators.md)
- [Abnormal off-exchange short-sale activity](abnormal-off-exchange-short-sale-activity.md)
- [Short interest measured in days of trading volume](short-interest-measured-in-days-of-trading-volume.md)

## Sources

- [FINRA consolidated short-sale volume on 30 December 2024](https://cdn.finra.org/equity/regsho/daily/CNMSshvol20241230.txt)
- [FINRA information notice on short sale volume data, May 10, 2019](https://www.finra.org/rules-guidance/notices/information-notice-051019)
- [FINRA short sale volume data catalog](https://www.finra.org/finra-data/browse-catalog/short-sale-volume-data)
