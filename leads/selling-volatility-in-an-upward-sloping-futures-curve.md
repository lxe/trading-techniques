# Selling volatility in an upward-sloping futures curve

**Lead L175A**

A rising volatility futures curve can favor short exposure as near contracts expire.

## Proposed rule

Use the inverse volatility fund SVXY only in contango, when deferred futures cost more than nearer ones. Record the tenors and rebalance clock before testing. The summary leaves both unspecified.

## Comparison

Compare after costs with leaving the capital idle. Check the change in portfolio Sharpe alongside the standalone Sharpe.

## Recorded result

Standalone Sharpe was 0.41–0.52. Portfolio Sharpe fell by 0.005–0.040.

## Research value

0 + 1 + 1 + 1 — Standalone short-volatility profits reduce portfolio Sharpe, but contract tenors and the decision clock are missing.

## Related leads

- [Conditional short-volatility exposure](conditional-short-volatility-exposure.md)
- [Short and medium volatility futures pairing](short-and-medium-volatility-futures-pairing.md)

## Sources

- [The VIX Futures Basis: Evidence and Trading Strategies](https://doi.org/10.3905/jod.2014.21.3.054)
- [QuantConnect VIX Central contango dataset](https://www.quantconnect.com/docs/v2/writing-algorithms/datasets/vix-central/vix-central-contango)
