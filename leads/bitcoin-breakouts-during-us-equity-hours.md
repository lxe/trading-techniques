# Bitcoin breakouts during US equity hours

**Lead L229**

Activity during US exchange hours might sustain Bitcoin breakouts until the close. A return history assembled before a fund launched can give a misleading estimate of the trade available in that fund.

## Proposed rule

At hourly checkpoints from 10:30 through 14:30 Eastern, average the 14- and 20-session means of absolute moves since 09:30 at that checkpoint. Buy above the greater of the opening and prior closing price multiplied by one plus that estimate, requiring price above session volume-weighted average. Delay execution five minutes. Allow one entry and exit at 15:55. Test a short counterpart with overnight gap agreement separately.

## Comparison

Compare a continuous daily clock, an ether blend and an inverted fade. Separate proxy years from actual fund trading. Replay the long-only trade at several weights under the same gross cap as index breakouts.

## Recorded result

Two years before fund launch generated 78% of development profit. On FBTC data in 2025–2026 the long-only variant lost an estimated 1.14% annually across 281 active days. The fade beat it and increasing size made portfolio results worse.

## Research value

3 + 3 + 2 + 1 — An apparently robust session effect depended on pre-launch data and reversed on the actual traded instrument.

Reproducibility 1/2 — These later portfolio Sharpe comparisons use the reported allocation endpoints and separate direction comparison. The summaries do not establish why the instrument changed behavior.

| Configuration | Sharpe |
| --- | --- |
| No breakout | 2.099 |
| Breakout scale 0.45 | 1.822 |
| Direction comparison, breakout | 1.882 |
| Direction comparison, fade | 1.924 |

## Related techniques

- [Breakout bands by time of day](../techniques/signals/checkpoint-breakout.md)

## Related leads

- [Bitcoin returns inside and outside US fund trading hours](bitcoin-returns-inside-and-outside-us-fund-trading-hours.md)
- [Intraday breakouts beyond equity indices](intraday-breakouts-beyond-equity-indices.md)
