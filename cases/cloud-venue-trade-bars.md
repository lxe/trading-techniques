# Two-venue trade aggregation

**implemented**

The reconstruction protocol fixed a preferred venue per instrument for the first and last prices. Its builder combined extrema, summed share volume and tracked the latest minute containing a trade. This produced a deterministic two-venue approximation with no claim to reconstruct trade sequence across exchanges.
