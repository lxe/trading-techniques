# Resuming metered data acquisition from an immutable raw cache

**implemented**

The Databento acquisition script computes cost for missing symbols, caches compressed raw data and converts it to parquet. Its filenames use dataset and symbol, so expanding the key to include dates and schema prevents accidental reuse across requests. The separate simulator fetcher provides another implementation reference.
