# Fusing adjacent symbol lookups in generated code

**implemented**

A compiler pass scanned generated C for adjacent membership tests and indexed reads of the same key and mapping. It skipped whitespace and comments, preserved the conditional error branch and called a helper returning hit, miss or error. The helper used a single lookup for exact dictionaries and separate operations for other mappings. This guard alone does not establish that a user-defined key has side-effect-free hashing. No isolated throughput comparison was reported for the rewrite.
