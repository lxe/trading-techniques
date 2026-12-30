# Building session statistics with prefix arrays

**implemented**

The parquet loader builds cumulative session arrays using a typical-price approximation. The SIP path prefers a reported bar VWAP when valid. Both allocate a dense minute representation. The recommended leading-gap test is especially relevant because the SIP path also constructs a backward-filled close array.
