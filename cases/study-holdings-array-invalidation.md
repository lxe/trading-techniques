# Keeping current prices visible through a holdings cache

**implemented**

A native portfolio adapter watched the dictionary of invested holdings and advanced a shared generation on dictionary events. A valuation reused paired arrays of holding and security pointers when both dictionary identity and generation matched. The regression fixture valued ten shares at 101, then added a short of five at 100 and checked signed value of 510 and absolute value of 1,510. The shared generation can force extra rebuilds across accounts. The source gives no isolated speed measurement for the array.
