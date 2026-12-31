# Tilting Bitcoin exposure with the ether exchange ratio

**Lead W079**

Relative strength in ether might signal when reducing the Bitcoin share of an existing crypto allocation is useful.

## Proposed rule

Using completed daily observations compare ETH divided by BTC with its 60-, 90- or 120-day average. Allocate equally above the average and hold 80% Bitcoin below it. Try 100% Bitcoin below the 90-day average separately.

## Comparison

Compare a fixed split with the inverse 90-day tilt. Preserve the existing crypto risk cap and execute both legs on the same clock.

## Recorded result

All four variants reduced Sharpe across four funding models and three cost levels. The inverse tilt beat each proposed rotation in every model. The limited-margin results lost 0.046 to 0.093 Sharpe.

## Research value

1 + 2 + 1 + 1 — An inverted allocation outperformed a seemingly plausible relative-strength tilt at several horizons.

## Related techniques

- [Testing direction with inverted and delayed signals](../techniques/design/inverted-controls.md)

## Related leads

- [Inverse-volatility allocation between Bitcoin and Ether](inverse-volatility-allocation-between-bitcoin-and-ether.md)
- [Momentum and contrarian rebalancing in crypto](momentum-and-contrarian-rebalancing-in-crypto.md)
- [Capping the ether trend signal with Bitcoin’s trend](capping-the-ether-trend-signal-with-bitcoins-trend.md)
