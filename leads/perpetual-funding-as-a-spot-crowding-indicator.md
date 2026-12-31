# Perpetual funding as a spot crowding indicator

**Lead L129**

Elevated financing may precede forced selling while negative funding in an uptrend may indicate a squeeze.

## Proposed rule

Average the latest nine eight-hour funding observations through prior 16:00 UTC. Halve Bitcoin exposure above both 3.5 basis points and the rolling 180-day 90th percentile. Multiply by 1.30 for nonpositive funding above the 100-day price trend. Cap at available spot capital and repeat for Bitcoin and Ether.

## Comparison

Compare the original trend allocation on the identical funding sample.

## Evidence limitation

The 2021–2026 funding screen reported a 0.062 Sharpe gain on Bitcoin, but the saved comparison shows identical results with the signal enabled, disabled, inverted or shifted. The claimed improvement remains unverified.

## Research value

1 + 3 + 1 + 0 — Conflicting stored and reported results show how to detect a filter that may have had no effect on holdings.

## Related leads

- [Tactical spot exposure after funding resets](tactical-spot-exposure-after-funding-resets.md)
- [Crypto crowding from perpetual funding rates](crypto-crowding-from-perpetual-funding-rates.md)
- [Bitcoin trend exposure adjusted for perpetual funding](bitcoin-trend-exposure-adjusted-for-perpetual-funding.md)
- [Spot Bitcoin and ether with separate funding signals](spot-bitcoin-and-ether-with-separate-funding-signals.md)

## Sources

- [Perpetual Futures Pricing](https://arxiv.org/abs/2310.11771)
- [Fundamentals of Perpetual Futures](https://arxiv.org/abs/2212.06888)
