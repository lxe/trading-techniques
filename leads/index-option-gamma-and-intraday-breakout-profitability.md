# Index option gamma and intraday breakout profitability

**Lead S5358**

An estimate of net option gamma may identify conditions in which intraday trend following pays more. A weaker trend premium need not imply a profitable reversal.

## Proposed rule

Compute a signed gamma exposure proxy from the previous session’s SPY options through 30 days to expiry. Freeze the convention for assigning dealer signs. Split QQQ breakout returns by negative versus nonnegative exposure before testing a veto.

## Comparison

Compare the veto with modest resizing and a separate fade targeting the session volume-weighted price with a stop at 2.5 times the estimated checkpoint move. Test each side after costs.

## Recorded result

Cutting the nonnegative group cost 0.083 development Sharpe. Sixteen reversal specifications on QQQ and SPY lost in both 2008–2014 and 2015–2024. Dealer positions were inferred from the chain.

## Research value

2 + 3 + 2 + 1 — Even the weaker state paid for trend exposure, so a large conditional spread did not justify suppressing or reversing the trade.

Reproducibility 1/2 — These 2015–2024 QQQ results split 2,513 dates by the prior gamma estimate. They allow a sign and cost comparison without establishing the dealers’ actual inventory.

| Gamma estimate | Dates | Sharpe at 1 bp | Sharpe at 2 bp |
| --- | --- | --- | --- |
| Negative | 1,201 | 1.93 | 1.67 |
| Nonnegative | 1,312 | 0.98 | 0.76 |

## Related techniques

- [Breakout bands by time of day](../techniques/signals/checkpoint-breakout.md)

## Related leads

- [Short-dated volatility and participation filters](short-dated-volatility-and-participation-filters.md)
- [Options-market conditions for intraday participation](options-market-conditions-for-intraday-participation.md)
- [Nasdaq breakout returns around a quarterly index option roll](nasdaq-breakout-returns-around-a-quarterly-index-option-roll.md)
- [Option-surface filters for Nasdaq entries](option-surface-filters-for-nasdaq-entries.md)

## Sources

- [The Market for 0DTE: The Role of Liquidity Providers in Volatility Attenuation](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4881008)
- [0DTEs: Trading, Gamma Risk and Volatility Propagation](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4692190)
