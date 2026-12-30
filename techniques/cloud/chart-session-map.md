# Decoding cloud equity charts into session returns

A cloud equity chart can encode a scalar sample, a daily candlestick or a downsampled display series. Recover the closing account value for each exchange session before computing returns. A plot with the correct ending balance can still assign every move to the wrong day.

## Decode one point at a time

Use the series metadata to select a decoder. These examples illustrate the formats handled by one adapter.

| Point layout | Equity value |
|---|---|
| Timestamp and scalar value | The scalar, including a reported zero |
| Timestamp, open, high, low, close | The fifth field |
| Named fields | The specified value field or the close for a candle |

Preserve the raw timestamp, epoch unit, time zone and series name. Reject an unexpected layout. A candle with values 100, 105, 97 and 101 ends at 101. Reading the first price instead would discard the current session's change.

## Resolve the session label

A timestamp of midnight UTC on Tuesday falls on Monday evening in New York. For an instant, convert using the exchange time zone and the series' valuation schedule. For an end-exclusive date label, decode the represented interval first. A calendar label for Tuesday can also mean Tuesday itself. Check the mapping against known closing marks around a weekend and a daylight-saving transition. Avoid choosing a shift by maximizing agreement with another equity curve.

Sort by valuation time and revision, then keep the final eligible point per required session. Flag multiple incompatible closes. Outer-join the expected exchange calendar and report missing sessions before considering any carry-forward policy. A downsampled chart may support monthly analysis while providing insufficient daily observations.

For consecutive closes 100, 101 and 99, the returns are 1% and approximately −1.9802%. Remove 101 and the observable change becomes −1% over two intervals. Do not count that change as a one-session return. Include the preceding close when the first session of a reporting window needs a return.

## Research value

1 + 2 + 1 + 0 — Misreading a candlestick or shifting its session can corrupt every daily comparison while leaving final wealth plausible.

## Project evidence

- [Chart point formats and session conventions](../../cases/cloud-chart-session-map.md)

## Related techniques

- [Reassembling paged cloud logs without losing repeated events](../cloud/audit-log-pages.md)
- [Converting bar-start timestamps to a common completion clock](../data/bar-label-normalization.md)
- [Paired block intervals for incremental performance](../validation/paired-bootstrap.md)
