# Midday signed trading volume as a predictor of the close

**Lead W007**

An imbalance between volume on rising and falling bars may reveal buying or selling that persists until the close.

## Proposed rule

Use one-minute SPY and QQQ bars after the opening auction. Sign volume by bar direction or weight it by the close’s position in the high–low range. Aggregate over the morning or 11:00–13:00 Eastern. At noon, 12:30 or 13:00 use only completed bars and hold in the indicated direction through the afternoon.

## Comparison

Require relative volume of 1.0, 1.1 or 1.3. Compare long-only, short-only and both directions with reversed signs. Treat signed bars as proxies for order flow because they cannot identify which side initiated each trade.

## Recorded result

All 16 variants in the auction-excluding comparison lost at double costs. Standalone Sharpe ranged from −1.50 to −0.56 in 2008–2014 and from −1.20 to −0.50 in 2015–2024. The original tick-based idea did not disclose sufficient rules for direct replication.

## Research value

2 + 2 + 2 + 1 — The rejection applies to two measurable bar-based proxies. It leaves open whether genuine trade direction contains information the bars discard.

## Related techniques

- [Measuring breakout participation against the same clock interval](../techniques/signals/clock-relative-volume.md)

## Related leads

- [Opening direction as a predictor of the final trading minutes](opening-direction-as-a-predictor-of-the-final-trading-minutes.md)
- [Intraday stock accumulation versus broad market effects](intraday-stock-accumulation-versus-broad-market-effects.md)
