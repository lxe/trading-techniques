# Randomized broker, account and strategy comparisons

**regression**

The test suite generates 10,000 broker inputs, 500 multi-asset ledgers and 25 synthetic strategy seeds. It checks fill direction and commission bounds, compares cash and value along the ledger, and perturbs fill-minute observations. Some comparisons are conditional on loading the native library. A Python-only pass cannot support a claim about Zig.
