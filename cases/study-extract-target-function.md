# Extracting daily allocations from a frozen rebalance routine

**implemented**

Two versions of a rebalance routine were selected by source digest. A syntax-tree transformation replaced the suffix starting at a known assignment with a return of the completed targets. Preparation disabled intraday momentum in an empty account and rolled daily history forward after each target calculation. The output held two weight series for each of 19 instruments. A holdings-dependent reserve rule lies outside the extraction assumptions. The reported replay timings combine this step with other preparation and compiled execution changes.
