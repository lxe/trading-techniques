# Trading bond ETF discounts at the next open

**Lead S5805**

A bond fund can close below its published net asset value. The next opening price determines how much of that apparent discount an order placed after publication can capture.

## Proposed rule

Rank nine exchange-traded funds by the discount of the closing market price to reported net asset value per share. Repeat for the six funds with heavier credit exposure. Allow an order at the next open only if the underlying valuation had been published before the decision deadline. If publication times are unknown, repeat with an extra session of delay.

## Comparison

Compare rebalancing every one, three or five sessions with a five-session rule that uses different thresholds for opening and closing a position. Separate the close-to-open price change from the return earned after entry. Repeat the analysis without 2022 and compare longer holding intervals.

## Recorded result

Without a trading band the study reported turnover of 90–530 times capital. The five-session rule with distinct thresholds in the credit group improved portfolio Sharpe by 0.020 at double costs but worsened maximum drawdown by 1.36 percentage points. Excluding 2022 changed the Sharpe difference to −0.029. These figures cannot distinguish rapid arbitrage from noise in the reported valuation.

## Research value

2 + 3 + 1 + 1 — The time between the valuation and the first feasible order can absorb the apparent discount. Measure the overnight move separately before assigning it to a strategy.

## Related techniques

- [Validating each input before caching a daily curve signal](../techniques/data/multistream-readiness.md)
- [Auditing a historical feed against an overlapping reference month](../techniques/data/overlap-feed-audit.md)

## Related leads

- [Year-round closed-end fund discounts after replacing estimated asset values](year-round-closed-end-fund-discounts-after-replacing-estimated-asset-values.md)
- [ETF share creation and redemption as a return signal](etf-share-creation-and-redemption-as-a-return-signal.md)

## Sources

- [The Anatomy of Bond ETF Arbitrage](https://www.bis.org/publications/anatomy-bond-etf-arbitrage)
- [The Recent Distress in Corporate Bond Markets: Cues from ETFs](https://www.bis.org/publications/bulletin-6-recent-distress-corporate-bond-markets-cues-etfs)
- [Apparent predictability and hidden dynamics of imperfectly observed valuation gaps](https://arxiv.org/abs/2612.46849)
