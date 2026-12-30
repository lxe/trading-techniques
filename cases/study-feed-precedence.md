# Resolving overlapping market feeds with explicit precedence

**implemented**

The local simulator loader ranks named free, Alpaca SIP and Databento files before concatenating and retaining the last duplicate for each symbol, day and minute. It also assigns default ranks to unfamiliar names. The proposed source tags and field validation extend that deterministic ordering.
