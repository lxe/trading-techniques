# Dealer Treasury inventory and settlement failures

Dealer inventory measures the net securities a group of intermediaries holds. Heavy inventory might predict compensation for absorbing supply, or continued selling as dealers shed risk. Register those directions separately. Sum the maturity buckets covering government bonds beyond seven years and standardize weekly levels over a trailing year. When inventory lies more than one standard deviation from its mean, take a signed duration position. In a separate experiment measure failed deliveries with log(1 + failures) and test a flight into government bonds when that series exceeds its own mean by 1.5 standard deviations.

## Weekly observation and trade clock

Choose a single reporting unit for the whole history. For example, use millions of dollars for both series. For failures, take the natural logarithm of one plus the nonnegative reported amount. Reject a missing or negative amount. Including the latest available report, compute each series’ mean and sample standard deviation over 52 weeks. Skip an incomplete or constant series.

Record the period end and first publication separately. One conservative schedule selects reports at least twelve calendar days old and already published by the previous close. At the first open of each trading week, take a fixed long Treasury fund weight above +1 inventory standard deviation, the opposite weight below −1, and cash otherwise. Hold until the next weekly decision. An inverted run flips both directions. The separate failed-delivery rule holds only the long side above +1.5.

## A reporting break that doubles inventory

Assume a reporting change replaces one bucket above eleven years with two, covering eleven through twenty-one years and everything longer. On the first new report, positions of 18 and 12 billion combine to 30 billion. Adding 25 billion from the seven-to-eleven bucket yields 55 billion. Against a mean of 40 and deviation of ten the score is +1.5. Retaining a stale 30 billion in the retired bucket would manufacture a +4.5 reading.

Calendar publication lags can remove most of the forecast horizon. Even a correctly dated report may be revised after its first publication. Using the latest archive with a fixed delay is an approximation to what was known at each decision.

Audit the maturity definitions on both sides of every series change. Compare a delayed weekly rebalance with a further one-week delay and a 52-week shift. Check inventory and failed deliveries separately against a continuously held duration basket. Save the count of eligible weeks and active weeks per direction.

## Research value

1 + 1 + 1 + 1 — This test needs a particular survey series and a credible release lag.

## Method reference

- [New York Fed primary dealer Treasury coupon positions over seven through eleven years](https://markets.newyorkfed.org/api/pd/get/PDPOSGSC-G7L11.json)
- [New York Fed primary dealer fails to deliver US Treasuries excluding TIPS](https://markets.newyorkfed.org/api/pd/get/PDFTD-USTET.json)
- [newyorkfed.org · primary dealers statistics](https://www.newyorkfed.org/markets/counterparties/primary-dealers-statistics)
- [Intermediary asset pricing: New evidence from many asset classes](https://ideas.repec.org/a/eee/jfinec/v126y2017i1p1-35.html)

## Project evidence

- [Dealer Treasury inventory and settlement failures](../../cases/study-dealer-inventory-congestion.md)

## Related techniques

- [Auditing the first observable filing](../data/filing-time.md)
- [Testing direction with inverted and delayed signals](../design/inverted-controls.md)
