# Advancing historical universe records with monotone cursors

**implemented**

The Python universe loop in the local simulator advances per-stock positions up to the preceding calendar day and accepts an observation no more than five calendar days old if its price is positive. The native path receives corresponding offsets, lengths and cursor arrays. The five-day policy is specific to this implementation.
