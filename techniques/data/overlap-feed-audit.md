# Auditing a historical feed against an overlapping reference month

Determine which features can safely use a candidate feed to extend a reference history. Reserve overlapping dates before looking at discrepancies. Include the opening and closing intervals, volatile sessions and corporate actions where available. A quiet month in one liquid instrument provides evidence only for that sample.

## Reconcile the keys first

Normalize identity, session, completion timestamp, price basis, quote currency and volume units. Resolve revisions under the same decision clock. Require unique keys per feed before joining, since duplicate rows can multiply matches. Outer-join both feeds to the calendar of required checkpoints.

| Result | What to record |
|---|---|
| Both feeds present | Comparable fields and any invalid observations |
| Reference only | Candidate gaps by instrument, session and time of day |
| Candidate only | Extra sessions, venue differences or a reference gap |
| Neither present | Expected checkpoints unsupported by either source |

For example, 980 matches against 1,000 reference bars imply 98% reference coverage. If the twenty omissions are the first minute of twenty separate sessions, every opening range in that sample could be incomplete.

## Compare the values and the resulting decisions

For each matched positive price, compute `10,000 × (candidate / reference − 1)` in basis points. A candidate close of 50.01 against 50 gives +2 bp. Report the median signed difference and upper quantiles of absolute differences separately for open, high, low and close. Compare volume in common units and report zero denominators separately from volume ratios. A consolidated feed can legitimately record more volume than a single venue.

Replay the same feature and threshold on each feed. Count changed signals and missing decisions separately, preserving the full expected schedule. Set tolerance and coverage limits by intended use before accepting the extension. Test the audit with an exact copy, a one-minute timestamp shift, missing opening bars and a doubled-volume session.

## Research value

1 + 2 + 1 + 1 — Matched intervals help distinguish a clock error from actual price disagreement.

## Method reference

- [DissidentAI/OHLCV-1m-PARQUET_1992_2026_MARKET_DATA](https://huggingface.co/datasets/DissidentAI/OHLCV-1m-PARQUET_1992_2026_MARKET_DATA)

## Project evidence

- [Auditing a historical feed against an overlapping reference month](../../cases/study-overlap-feed-audit.md)

## Related techniques

- [Testing history queries at the decision clock](../data/history-boundary.md)
- [Testing that later prices cannot change submitted orders](../simulation/fill-perturbation.md)
