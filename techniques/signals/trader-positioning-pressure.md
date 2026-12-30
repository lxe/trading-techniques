# Hedging pressure and changes in speculative positioning

Weekly futures reports break open interest into trader categories. One hypothesis is that commercial demand to hedge transfers a premium to whoever accepts the other side, while a recent surge in speculative buying predicts reversal. In commodities, compute producer net shorts and managed-money net longs as fractions of open interest. Take the four-report change in the second fraction. Standardize each input within a rolling year of reports. Subtract half the standardized change from half the standardized hedging level. Rebalance every other week when a newly available score lies outside a neutral interval of −0.5 to +0.5.

## Release-aware weekly scores

Match the contract, reporting category and position date. Producer net shorts are short contracts minus long contracts. Managed-money net longs use the opposite subtraction. Divide each by total open interest for the same contract group and week. Skip missing or zero open interest.

For example, use the current and preceding 51 valid weekly observations for each standardized input. Subtract the mean and divide by the sample standard deviation. The four-week change needs four additional earlier reports. Require consecutive report weeks and nonzero dispersion. Archive the version of each release actually available at the cutoff.

Select every second trading week from a fixed starting Monday. At that week’s first open, use only reports published by the previous close. Take a fixed long weight above +0.5, an equal short weight below −0.5 and cash otherwise. Hold to the next scheduled rebalance. Specify the tradable contract and roll schedule independently of the report’s market code.

## High hedging with offsetting flow

Consider 200,000 open contracts with producers short 70,000 and long 20,000. Their net short share is 25%. Managed money now holds a net 30,000 contracts, or 15%, up from 10% four reports ago. Suppose the resulting standardized values are +1.4 for hedging and +1.8 for speculative flow. The composite is −0.2, inside the neutral band despite unusually heavy hedging.

The financial futures report has different categories. Mapping a producer's net short to an asset manager’s net long changes the underlying hypothesis. Missing weeks can also stretch a four-row difference beyond one month. A report’s position date precedes its release, and downloaded archives may include subsequent corrections.

Maintain a category and direction map per contract. Store both dates, delay availability by another week, and drop a category at a time. Compare against price momentum and a passive basket with the same volatility budgets. A sign inversion should share the original threshold and rebalance clock.

## Research value

1 + 2 + 0 + 1 — Observation dates and publication dates differ for positioning reports.

## Method reference

- [CFTC Traders in Financial Futures positioning reports](https://publicreporting.cftc.gov/resource/gpe5-46if.json)
- [CFTC disaggregated commodity positioning reports](https://publicreporting.cftc.gov/resource/72hh-3qpy.json)
- [cftc.gov · HistoricalCompressed](https://www.cftc.gov/MarketReports/CommitmentsofTraders/HistoricalCompressed/index.htm)
- [A Tale of Two Premiums: The Role of Hedgers and Speculators in Commodity Futures Markets](https://ideas.repec.org/a/bla/jfinan/v75y2020i1p377-417.html)

## Project evidence

- [Hedging pressure and changes in speculative positioning](../../cases/study-trader-positioning-pressure.md)

## Related techniques

- [Auditing the first observable filing](../data/filing-time.md)
- [Separating a signal from passive exposure](../design/matched-controls.md)
