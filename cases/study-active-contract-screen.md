# An unused contract in the portfolio feasibility report

**regression**

The original report could include a contract associated with an underlying that had zero fills. The revised screen intersected eligible symbols with traded names and deduplicated contract labels. A later test included a short exposure mapped to a two-contract bundle and required the bundle to appear for eligible sizes. Replaying a history without that symbol had to remove the bundle. The implementation uses a historical set of traded names and a 25% maximum size step. It does not establish per-order execution feasibility or verify every intraday routing condition.
