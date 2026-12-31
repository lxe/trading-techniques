# Year-round closed-end fund discounts after replacing estimated asset values

**Lead W025**

An unusually low price relative to fund assets might recover outside seasonal buying windows. A poor estimate of asset value could also create the apparent discount.

## Proposed rule

Compute price divided by published net asset value minus one. Rank funds by how unusual the discount is relative to the last 63 or 252 observations. Compare buying below minus two standard deviations with buying the widest and selling the narrowest discounts. Delay orders until both observations are available.

For a stricter entry, require the discount to be below −8% and more than two standard deviations below its 252-session mean. Separately, compare a rebound entry one session after a rights subscription expires with similarly discounted funds that had no offering. Record the ex-rights date and the subscription deadline separately.

## Comparison

Replace estimates based on equity, credit and Treasury returns with actual fund values. Compare equity hedges for nonmunicipal funds and duration hedges for municipal funds. Stress half-spreads from 15 to 35 basis points.

## Recorded result

All seven tests on ten funds using published asset values lost in both periods. With 43 nonmunicipal funds a weekly hedged variant reached 0.17 development Sharpe but fell to −0.13 at a 35 basis point half-spread. All thirteen nonmunicipal configurations lost in 2022–2024. Twelve municipal funds beat the inverted ranking yet suffered 36.4% earlier drawdown. No isolated comparison establishes how the rights-offering trade performed.

## Research value

2 + 3 + 2 + 1 — Improved asset values and index hedges did not remove the common widening of discounts. Reversing the ranks answered a different question from whether the trade survived costs.

## Related techniques

- [Testing a hedge under both gross and net exposure limits](../techniques/portfolio/paired-risk-limits.md)

## Related leads

- [Municipal closed-end funds around the July income cycle](municipal-closed-end-funds-around-the-july-income-cycle.md)
- [Year-end rebounds in business development companies under a credit cap](year-end-rebounds-in-business-development-companies-under-a-credit-cap.md)
- [Closed-end discount spreads under competing buying-power limits](closed-end-discount-spreads-under-competing-buying-power-limits.md)
- [Closed-end fund discounts during the December rebound](closed-end-fund-discounts-during-the-december-rebound.md)
- [Trading bond ETF discounts at the next open](trading-bond-etf-discounts-at-the-next-open.md)

## Sources

- [CEF Connect closed-end fund pricing history API](https://www.cefconnect.com/api/v3/pricinghistory/)
- [PIMCO Dynamic Income Fund market price and net asset value](https://www.cefconnect.com/fund/PDI)
