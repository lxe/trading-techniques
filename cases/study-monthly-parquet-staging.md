# Staging monthly Parquet shards before filtering a long history

**implemented**

The 2008–14 downloader used one monthly transfer, DuckDB filtering and staged compressed outputs. A performance note reports 5,410,238 one-minute rows across seven ETFs and 1,763 trading days. The historical symbol mapping included QQQQ. The script’s partition-size shortcut motivated the stricter manifest test.
