# Chart point formats and session conventions

**implemented**

A chart reader accepted scalar values, named closes and the fifth field of timestamped candlesticks, then converted epoch seconds to New York dates. A separate equity series adapter shifted normalized labels by one calendar day and selected observed equity sessions. These conversions depended on the input representation. Neither conversion alone establishes the timestamp meaning for an unfamiliar chart.
