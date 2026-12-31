# Off-exchange volume share with split-consistent denominators

**Lead W084**

A high fraction of off-exchange trading may signal crowding. Mixing share units across feeds creates a false shift in the ranking.

## Proposed rule

Divide total off-exchange shares by raw consolidated shares. Reconcile reporting facilities through coverage changes. Rank low average shares over five, ten and twenty sessions or exclude the highest decile. Compare levels with changes over 63 sessions.

## Comparison

Reconstruct raw consolidated volume on both sides of splits and check that the fraction stays between zero and one. Compare the ranking with short volume divided by off-exchange volume, which measures a different quantity.

## Recorded result

After correcting the share-volume denominator for splits, the one-day rank correlation with returns was −0.0066 for large caps and −0.0031 for midcaps, with t-statistics of −2.22 and −1.51. The relationship weakened at five, twenty and 63 days. In the large-cap portfolio, excluding the highest 10% or 20% by off-exchange share cut Sharpe from 0.952 to 0.635 or 0.399 respectively.

## Research value

2 + 3 + 1 + 1 — A real denominator mismatch can create enormous apparent variation before a predictive signal is even calculated.

Reproducibility 1/2 — The reported volumes allow a direct check of the dilution factor for the same numerator. Separate trading results are unavailable.

| Denominator | Millions of shares |
| --- | --- |
| Adjusted consolidated volume | 511.6 |
| Raw consolidated volume | 12.8 |

## Related techniques

- [Reconstructing ex-date distributions in a raw-price simulation](../techniques/data/raw-action-accounting.md)

## Related leads

- [Short-exempt trading activity across reporting eras](short-exempt-trading-activity-across-reporting-eras.md)
- [Buying the largest stock losers after market crashes](buying-the-largest-stock-losers-after-market-crashes.md)
- [Off-exchange short volume restricted to rising stock days](off-exchange-short-volume-restricted-to-rising-stock-days.md)
- [Abnormal off-exchange short-sale activity](abnormal-off-exchange-short-sale-activity.md)

## Sources

- [Hard to Fool: A Bounded LLM Research Loop for Quantitative Finance, and What Two Dozen Campaigns Found](https://arxiv.org/abs/2611.06607)
- [FINRA consolidated short-sale volume on 30 December 2024](https://cdn.finra.org/equity/regsho/daily/CNMSshvol20241230.txt)
- [FINRA information notice on short sale volume data, May 10, 2019](https://www.finra.org/rules-guidance/notices/information-notice-051019)
- [FINRA historical weekly OTC trading summary](https://api.finra.org/data/group/otcMarket/name/weeklySummaryHistoric)
- [FINRA weekly OTC trading summary](https://api.finra.org/data/group/otcMarket/name/weeklySummary)
