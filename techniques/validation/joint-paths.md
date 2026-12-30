# Joint block sampling for portfolio stress

Stress several portfolios on exactly the same synthetic market histories. Draw whole sessions across all instruments together so that a hedge and the loss it might offset occur on the same path.

## Construct the session records

For each instrument and date, store the overnight gap `open / previous_close − 1` and the intraday return `close / open − 1`. Use a consistent adjustment basis and positive price series for this construction. Include any intraday bars needed by the strategy as relative prices within the session. Keep costs, liquidity inputs and availability flags synchronized. Distinguish closed markets from missing observations. A missing required session needs an explicit exclusion or replay policy.

## Draw joint blocks

Choose a path length, seed and mean block length L of at least one session. With n eligible source sessions, one circular stationary bootstrap is

```text
i = uniform integer in [0, n)
for each destination session:
    append the complete cross-asset record at i
    with probability 1/L: i = fresh uniform integer in [0, n)
    otherwise:            i = (i + 1) mod n
```

Record the drawn indices. The wrap from last to first is a synthetic seam. If a calendar event matters, specify how source events map onto destination dates. Forcing a crisis phase creates a conditional scenario and changes the sampling distribution.

## Replay the intraday sequence

Seed indicators with a fixed earlier history and initialize every candidate from its declared state. Multiply the previous synthetic close by one plus the sampled gap, mark overnight holdings, process opening orders and then apply the sampled intraday path. Recompute indicators on the new path.

A 4% overnight decline followed by a 2% intraday rebound gives a total return of −2.08%. A hedge opened after the gap cannot earn an overnight gain. Replay the original index sequence as a control and verify prices, orders and equity. Compare sampled gaps, correlations and volatility clustering with the original data.

## Research value

1 + 2 + 1 + 0 — Independent resampling destroys the shocks and offsets that drive portfolio risk.

## Method reference

[Politis and Romano, The Stationary Bootstrap](https://www.tandfonline.com/doi/abs/10.1080/01621459.1994.10476870)

## Project evidence

- [Paired market paths for scenario testing](../../cases/stress.md)

## Related techniques

- [Paired block intervals for incremental performance](../validation/paired-bootstrap.md)
- [Measuring dependence on a single crisis](../validation/event-concentration.md)
- [Resampling contiguous blocks of realized portfolio returns](../validation/realized-return-blocks.md)
