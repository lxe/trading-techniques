# Aligning a funding benchmark with the simulation calendar

**implemented**

The market-store builder prefers DGS3MO and converts annual percentages by dividing by 100 and 252. It uses forward and backward filling in its reference series. A strict availability-aware variant should flag leading gaps explicitly. The project’s free-data fetcher records the underlying FRED endpoint.
