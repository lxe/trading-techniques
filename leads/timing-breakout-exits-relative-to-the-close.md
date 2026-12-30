# Timing breakout exits relative to the close

**Lead L156**

Directional flows may persist during the first five minutes of closing imbalance dissemination.

## Proposed rule

Move liquidation from ten to five minutes before the exchange close, usually 15:50 to 15:55 Eastern. Test offsets of seven, six, five and four minutes. Keep intraday entry rules fixed and verify the actual fill bar and interaction with the closing rebalance.

## Comparison

Compare the original exit, a 15:58 exit and one-minute execution delay.

## Recorded result

Exiting Nasdaq breakouts at 15:55 Eastern instead of 15:50 raised standalone Sharpe at double costs from 1.04 to 1.19 across 2018–2024 and helped in all seven years. The final minute before 15:55 contributed 2.85 basis points on average across 236 active days.

## Research value

3 + 3 + 2 + 1 — Delaying liquidation helped in seven consecutive years, and isolating the final minute identifies the fill timing that needs verification.

## Sources

- [Intraday Share Price Volatility and Leveraged ETF Rebalancing](https://ideas.repec.org/a/oup/revfin/v20y2016i6p2379-2409..html)
- [Who trades at the close? Implications for price discovery and liquidity](https://ideas.repec.org/a/eee/finmar/v66y2023ics1386418123000502.html)
