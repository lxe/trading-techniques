# Morning bond and credit moves as equity predictors

**Lead L086**

Interest-rate and credit shocks may reach equities later in the same session.

## Proposed rule

From 09:30 to 11:30 Eastern measure TLT return signed by prior 60-day SPY–TLT correlation outside ±0.10 and HYG return net of its lagged IEF beta. Standardize both with prior morning volatility and average. On full sessions trade SPY in that direction from 11:31 to 15:55 when magnitude reaches one.

## Comparison

Compare SPY morning momentum, isolate both inputs and delay both fills a minute.

## Recorded result

Across 205 trades in seven years the fund implementation produced 0.112 excess-return Sharpe. Doubling costs pushed it to −0.024, and adding a one-minute delay at doubled costs lowered it to −0.070. Standard futures also missed 34 high-volatility entries because sizing rounded to zero.

## Research value

3 + 3 + 2 + 1 — Whole-contract sizing dropped 34 high-volatility entries, selectively removing the events the intraday rule sought to trade.

## Project evidence

- [Using morning credit and rate moves to test afternoon equity direction](../cases/study-morning-credit-lead.md)

## Related techniques

- [Using morning credit and rate moves to test afternoon equity direction](../techniques/signals/morning-credit-lead.md)

## Sources

- [Common shocks in stocks and bonds](https://ideas.repec.org/p/nbr/nberwo/28184.html)
- [Common shocks in stocks and bonds](https://ideas.repec.org/a/eee/jfinec/v142y2021i2p880-904.html)
- [Common shocks in stocks and bonds](https://www.nber.org/papers/w28184)
