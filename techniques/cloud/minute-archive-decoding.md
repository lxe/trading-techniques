# Decoding LEAN equity minute trade and quote archives

To mirror a historical equity feed locally, decode trades and quotes as two observation streams. Their price units match in the archive convention below, but the column positions and meaning of a missing row differ.

## Decode the wire format

Verify the instrument, trading date, archive type and member count first. In the LEAN US equity minute layout used here, each row begins with milliseconds since New York midnight on the archive date. That value marks the start of a minute. Add 60,000 milliseconds in the local trading clock to obtain the interval end. Keep the original encoded price integers until the unit conversion is explicit.

| Stream | Zero-based columns | Conversion |
|---|---|---|
| Trade | 1, 2, 3, 4 | Divide open, high, low and close by 10,000. |
| Trade | 5 | Preserve share volume. |
| Quote | 4 and 9 | Divide closing bid and ask by 10,000. |
| Quote | 5 and 10 | Retain displayed sizes separately with their declared units. |

For example, a start value of 34,200,000 produces a 09:31 end. A trade close of 1,001,000 becomes $100.10. Encoded bid and ask values of 1,000,900 and 1,001,100 give $100.09 and $100.11. Verify that the decoded close lies within the trade range and that positive quotes follow the chosen lock and cross policy.

## Preserve missing observations

Inventory both archive types independently, including quote-only days. Require unique instrument and interval keys within each stream. Outer-join on those keys and retain separate flags for observed trades, bids and asks before any carry-forward. A quote-only minute can update the book while leaving trade volume at zero when trade coverage is confirmed. An absent trade archive leaves volume unknown.

For a regression test, remove the middle quote from three trade minutes. A carried valuation may retain the earlier mark with its original timestamp. The middle minute must still fail an execution rule requiring a newly observed quote. Repeating the conversion must leave timestamps and price scales unchanged.

## Research value

2 + 2 + 1 + 0 — Column offsets and mixed units can turn a displayed size into a plausible but false execution price.

## Project evidence

- [Minute archive conversion into local columns](../../cases/cloud-minute-archive-decoding.md)

## Related techniques

- [Converting bar-start timestamps to a common completion clock](../data/bar-label-normalization.md)
- [Combining venue quotes and depth at a minute boundary](../cloud/venue-book-depth.md)
- [Reconstructing ex-date distributions in a raw-price simulation](../data/raw-action-accounting.md)
