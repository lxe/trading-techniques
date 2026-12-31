# Off-exchange volume share with split-consistent denominators

**Lead W084**

A high fraction of off-exchange trading may signal crowding. Mixing share units across feeds creates a false shift in the ranking.

## Proposed rule

Divide total off-exchange shares by raw consolidated shares. Reconcile reporting facilities through coverage changes. Rank low average shares over five, ten and twenty sessions or exclude the highest decile. Compare levels with changes over 63 sessions.

## Comparison

Reconstruct raw consolidated volume on both sides of splits and check that the fraction stays between zero and one. Compare the ranking with short volume divided by off-exchange volume, which measures a different quantity.

## Recorded result

The feed audit identified approximately 511.6 million adjusted shares versus 12.8 million raw shares for NVDA on June 15, 2018. Using the adjusted denominator would shrink the fraction roughly fortyfold. This is evidence of a unit mismatch only. Portfolio performance remains unverified.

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
