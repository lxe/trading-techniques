# Building session statistics with prefix arrays

Build one cumulative record per completed minute when a strategy repeatedly asks for the session high, low, volume and volume-weighted price. Partition by instrument and exchange session. Sort by bar availability time and resolve duplicate deliveries before accumulating.

At each new session, clear the previous mark and initialize the high to negative infinity, low to positive infinity, volume and price-volume to zero. For each eligible observed trade bar, update the extrema, last observed time and mark. For a positive volume `v`, add `v` to volume and `v × price` to price-volume. Use the reported within-bar volume-weighted price where available. The alternative `(high + low + close) / 3` is a proxy and should carry a flag.

Store each cumulative value after processing its bar. A query returns the last prefix available through the decision sequence. Mask extrema until an eligible observation exists and the ratio until cumulative volume is positive. A missing minute can carry a valuation mark without contributing volume or changing its observation time.

## A missing middle minute

Suppose the representative prices are 100, missing and 103, with volumes 200, zero and 100. The final price-volume sum is 30,300 and total volume is 300, so the weighted price is 101. A forward-filled price series happens to average 101 too. Increase the final volume to 400 and the weighted price becomes 102 while that unweighted average remains unchanged.

Compare every prefix with a direct reduction over eligible bars. Include an empty open, an early close and the next session’s first observation. Changing a later bar must leave all earlier prefixes unchanged.

## Research value

1 + 2 + 0 + 0 — Incremental aggregates avoid repeatedly scanning the entire trading session.

## Project evidence

- [Building session statistics with prefix arrays](../../cases/study-cumulative-minute-features.md)

## Related techniques

- [Breakout bands by time of day](../signals/checkpoint-breakout.md)
- [Testing history queries at the decision clock](../data/history-boundary.md)
