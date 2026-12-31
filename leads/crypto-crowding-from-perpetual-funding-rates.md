# Crypto crowding from perpetual funding rates

**Lead S5166**

Elevated funding may identify crowded long positions vulnerable to liquidation.

## Proposed rule

Aggregate eight-hour Bitcoin and Ether perpetual funding observations over 3, 7, 14 or 21 days. Compare exposure reductions across the proposed 25–60% funding range, making each print available only after publication.

## Comparison

Exclude 2020 and compare the later crypto allocation directly. The longer window’s apparent gain nearly disappeared outside that year.

## Recorded result

All seven funding-based filters lowered crypto Sharpe from 0.837 to 0.754–0.795 over 2021–24. Excluding 2020 reduced the 21-day variant’s apparent portfolio improvement from 0.013 to 0.0005.

## Research value

1 + 2 + 1 + 1 — Excluding 2020 erases nearly all of the funding filter’s apparent portfolio improvement.

## Related techniques

- [Cross-sectional momentum with perpetual funding](../techniques/signals/funded-momentum.md)

## Related leads

- [Crypto momentum after perpetual funding](crypto-momentum-after-perpetual-funding.md)
- [Perpetual funding as a spot crowding indicator](perpetual-funding-as-a-spot-crowding-indicator.md)
- [Bitcoin trend exposure adjusted for perpetual funding](bitcoin-trend-exposure-adjusted-for-perpetual-funding.md)
- [Spot Bitcoin and ether with separate funding signals](spot-bitcoin-and-ether-with-separate-funding-signals.md)

## Sources

- [Binance futures funding rate history endpoint](https://fapi.binance.com/fapi/v1/fundingRate)
