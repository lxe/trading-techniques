# Invalidating binary market caches when inputs change

**implemented**

The local simulator loader checks the newest minute and selected daily file times and checks for missing volatility-index data. Its builder also reads a risk-free rate file outside that named timestamp list. A complete dependency manifest would cover that case. A performance note describes loading the enlarged historical cache once before worker creation.
