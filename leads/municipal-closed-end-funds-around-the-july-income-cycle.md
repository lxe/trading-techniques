# Municipal closed-end funds around the July income cycle

**Lead L238D**

Reinvestment demand around midyear may narrow municipal fund discounts, while a duration rally can create similar price behavior.

## Proposed rule

Enter a fixed four-fund municipal closed-end basket after June 20 and hold 15 sessions. Archive the eligible constituents before running a replication because the summary omits their names. Track total returns on both shares and underlying net assets.

## Comparison

Compare a municipal bond index fund at 1.4 times exposure. Move the trade to December and isolate the effects of replacing the existing year-end basket.

## Recorded result

Discount compression was positive in eight of ten later windows. Earlier performance lagged the duration control, and the estimated discount contribution had the opposite sign. December substitutions also hurt the original basket.

## Research value

2 + 2 + 1 + 1 — Attribution changed across regimes even though average fund returns were positive in both.

Reproducibility 1/2 — Reported total returns and estimated discount contributions are percentages per window. Components need not add exactly.

| Period | Share return | Net asset return | Discount contribution |
| --- | --- | --- | --- |
| 2008–2014 | 0.30% | 0.72% | −0.41% |
| 2015–2024 | 2.26% | 1.08% | 1.16% |

## Related techniques

- [Finding calendar shortcuts in strategy code](../techniques/validation/calendar-literal-audit.md)
- [Reconstructing ex-date distributions in a raw-price simulation](../techniques/data/raw-action-accounting.md)

## Related leads

- [Corporate credit around the July coupon cycle](corporate-credit-around-the-july-coupon-cycle.md)
- [Year-round closed-end fund discounts after replacing estimated asset values](year-round-closed-end-fund-discounts-after-replacing-estimated-asset-values.md)
- [Closed-end fund discounts during the December rebound](closed-end-fund-discounts-during-the-december-rebound.md)
- [Year-end rebounds in business development companies under a credit cap](year-end-rebounds-in-business-development-companies-under-a-credit-cap.md)

## Sources

- [CEF Connect closed-end fund pricing history API](https://www.cefconnect.com/api/v3/pricinghistory/)
