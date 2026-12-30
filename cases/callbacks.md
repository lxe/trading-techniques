# Out-of-order fills and incomplete restoration

**regression**

The audit reproduced a second liquidation when a filled order appeared before holdings updated. A failed instrument migration could also leave overlapping exposure, and a missing history response could cause an empty rebalance. Regression cases 37–45 and 57–66 encode delayed state, data outages, cross-session locks, split histories and partial universes. The later hardening tests cover missing history and restart recovery.
