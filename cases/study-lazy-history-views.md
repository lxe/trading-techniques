# Serving history slices without building a full data frame

**implemented**

The simulator’s FastHistoryFrame wraps per-symbol arrays and defers concatenation until its table fallback is invoked. Daily retrieval slices the stored columns by date and count. This optimization describes that daily interface. The minute-history path has a different implementation.
