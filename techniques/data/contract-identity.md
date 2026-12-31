# Keeping futures signals on identifiable contracts

A futures return must follow the contract held through the measurement interval. A curve signal needs simultaneous quotes for two distinct maturities. Keep both calculations independent of the display symbol used to stitch contracts into a continuous chart.

## Contract selection and marks

Store venue, root, unique contract ID, expiry, multiplier, quote currency, observation time and availability time. Freeze a roll rule that uses only information known at the selection cutoff. If it depends on daily volume, do not use today’s final volume before publication. Resolve each order to the actual expiry and retain the filled contract in position state until a fill changes it.

For a curve spread, select two eligible contracts with increasing expiry and the same underlying and price units. Require a common observation time or a declared maximum quote age and time difference. Flag a missing, stale or duplicated leg and suppress that spread.

## Overnight marks and rolls

Suppose March goes from 100.00 to 100.10 overnight and June goes from 102.00 to 102.10. A chart that switches from March to June appears to rise 2.1%. Holding March gives a price return of 0.1%. Holding June gives about 0.098%. Neither percentage measures the return on posted margin.

For a full roll from March into June, calculate gross profit in the quote currency as

```text
old signed quantity × old multiplier × (old exit − old initial mark)
+ new signed quantity × new multiplier × (new final mark − new entry)
```

Subtract trading costs once. For partial rolls, mark each open lot separately. If March was held through morning and its mark is missing, flag the return as unavailable even with a complete June quote. In a regression test, hold both contracts’ prices flat at different levels across the switch. Gross trading profit should be zero.

## Delivery deadlines and roll orders

For a physically delivered contract, work backward from the applicable first notice date, last trading date and any earlier broker deadline. For example, model a roll five exchange sessions before first notice and move it earlier if the broker requires it. Include a holiday in the fixture so subtracting calendar days would give a different answer. A five-session buffer is a scenario assumption. Read the actual deadlines for each expiry from the contract and broker calendars.

Compare a calendar spread order with two separate orders. For the latter, delay or reject the second fill and mark the remaining exposure until it is resolved. Booking both legs at one spread price would hide the exposure during that interval.

## Research value

1 + 2 + 1 + 1 — A continuous price series hides which contract could actually be filled at a roll.

## Project evidence

- [Overnight shock continuation](../../cases/overnight.md)
- [Commodity curve signal traded through funds](../../cases/carry.md)

## Related techniques

- [Testing history queries at the decision clock](../data/history-boundary.md)
- [Testing account size with discrete positions](../portfolio/scale-ladder.md)
- [Distinguishing front-end easing from a rise in long yields](../signals/bull-steepening-trigger.md)
- [Measuring currency drift across regional trading hours](../signals/currency-session-segmentation.md)
- [Following the trend of a Treasury maturity spread](../signals/curve-spread-trend.md)
- [Ranking futures by trailing return skewness](../signals/futures-tail-asymmetry.md)
- [Ranking short-term reversals across futures markets](../signals/normalized-futures-reversal.md)
