# Crypto option volatility and the slope of bitcoin futures

**Lead W019**

A steep futures curve during ordinary option pricing may describe a different market from an inverted curve during a volatility spike. The two measurements must be available on the same clock.

## Proposed rule

For each completed day compare the Deribit bitcoin volatility index with annualized twenty-day realized volatility in the same units. Pair their ratio with the annualized percentage difference between the second and first listed bitcoin futures, using the actual spacing between expiries. Keep a separate no-signal state before the option index becomes available.

## Comparison

Compare each input separately and jointly. Measure the next 21 days of spot returns, lag the inputs and check the ordering across slope quartiles. A slope diagnostic measures future directional returns, whereas trading the futures spread itself has a distinct payoff.

## Recorded result

During 2021–2024 the difference between implied and realized volatility had a correlation of −0.017 with subsequent 21-day bitcoin returns. Reported subsequent returns across the futures slope quartiles were 3.8%, 1.2%, 8.3% and 5.6%, without a consistent ordering. The summary gives no matched result for the joint ratio rule.

## Research value

2 + 2 + 1 + 1 — The difference and ratio need not rank dates alike. Weak individual diagnostics do not establish the value of their interaction.

## Related techniques

- [Timing equity exposure with an implied-minus-realized variance proxy](../techniques/signals/implied-realized-variance.md)

## Related leads

- [Bitcoin cash and carry after charging both legs](bitcoin-cash-and-carry-after-charging-both-legs.md)
- [Perpetual funding as a spot crowding indicator](perpetual-funding-as-a-spot-crowding-indicator.md)

## Sources

- [Deribit volatility index history API](https://www.deribit.com/api/v2/public/get_volatility_index_data)
