# Preserving dated purchase restrictions across trading sessions

**regression**

A per-session purchase counter was previously cleared at the daily reset. The revision keeps settlement-date buckets, persists newly recorded purchases and can reconstruct a restriction from a terminal ticket without a callback. Fixtures cover an 80-unit ticket, a same-day restart and a Friday purchase that remains restricted on a trading Monday until Tuesday. The in-memory order counter suppresses repeated cumulative reports. The inspected restore code rebuilds dated balances, so deduplication of every late callback across a process restart still requires a separate test.
