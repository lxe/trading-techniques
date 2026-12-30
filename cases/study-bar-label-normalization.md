# Converting bar-start timestamps to a common completion clock

**implemented**

The Alpaca loader documents a one-minute shift for UTC bar starts. The parquet runtime converts to New York time and keeps local end minutes 571–960. Calendar tests distinguish regular closes from 13:00 closes. A calendar-specific session filter is a necessary additional check when applying a general regular-hours mask.
