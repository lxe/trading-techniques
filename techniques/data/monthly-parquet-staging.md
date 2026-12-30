# Staging monthly Parquet shards before filtering a long history

Stage complete monthly Parquet files locally when the cost of many small remote requests outweighs the extra bytes transferred. Benchmark the same month and filter through both paths. Measure elapsed time, requests including retries, transferred bytes, peak disk use and any transfer charges. Require equal selected keys and values before comparing speed.

For instance, seven years have 84 monthly shards. Forty range requests per shard imply 3,360 requests. One full transfer per month implies 84 before retries or redirects. A full object can still be slower if the desired projection is tiny or storage is constrained.

## Give each month a reproducible identity

Record the upstream object and revision, month boundaries and source time zone. Use half-open intervals so an observation exactly at next month’s start has one owner. If the provider partitions by UTC and the requested dates are exchange sessions, include any neighboring shards needed to cover the full sessions.

Define the output by the source identity plus the requested fields, symbol and alias mapping, date predicate and transformation version. A wider symbol list invalidates an old filtered partition even when the raw object is unchanged.

## Resume after interruption

1. Reuse a completed partition only if its identity, checksum and schema match the request.
2. Otherwise stream the raw month to a temporary file. Validate the object length, available checksum and Parquet footer. Honor provider retry and access limits.
3. Apply the projection and filters locally. Record row count, distinct symbols, first and last times per symbol, gaps and duplicate keys. Check an empty result against expected coverage.
4. Validate the compressed output, publish it atomically and mark the partition complete. Release temporary data according to the retention policy.

An interruption during month 70 should leave the first 69 completed partitions reusable. Corrupt one footer to test recovery. Before publishing the combined history, sort by instrument and time and check for duplicates and unexpected gaps across month boundaries.

## Research value

0 + 1 + 0 + 0 — Partitioning makes repeated reads cheaper but matters mostly once the data exceeds memory.

## Method reference

- [DissidentAI/OHLCV-1m-PARQUET_1992_2026_MARKET_DATA](https://huggingface.co/datasets/DissidentAI/OHLCV-1m-PARQUET_1992_2026_MARKET_DATA)

## Project evidence

- [Staging monthly Parquet shards before filtering a long history](../../cases/study-monthly-parquet-staging.md)

## Related techniques

- [Checking which components ran during a stress window](../validation/stress-coverage.md)
- [Testing history queries at the decision clock](../data/history-boundary.md)
