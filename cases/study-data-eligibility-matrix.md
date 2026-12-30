# Checking data eligibility before a simulation starts

**implemented**

The local completeness auditor enumerates a 21-ETF universe and checks minute files, columns, session presence and factor files. Its valid-quote threshold influences the displayed warning. A low quote fraction by itself is not appended to the failure list. An experiment requiring actionable quotes therefore needs a separate enforcement check.
