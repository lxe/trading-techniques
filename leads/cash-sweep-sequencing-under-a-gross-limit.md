# Cash sweep sequencing under a gross limit

**Lead L059**

Buying the cash proxy first can crowd out risk positions and small limit breaches can trigger needless turnover.

## Proposed rule

At day-end target BIL up to the unused gross allowance. Preserve existing rebalance bands and trim BIL first if projected exposure exceeds the limit. Submit BIL reductions before other adjustments and BIL additions last.

## Comparison

Compare with resetting all targets on a breach. Measure missed risky allocations, idle cash, excess turnover and final gross after rounding.

## Recorded result

The execution audit found that a projected exposure breach could erase every trading band and that purchasing the cash fund first consumed capacity needed for equity orders. The implementation subsequently introduced a targeted trim. The audit did not isolate its return contribution.

## Research value

3 + 3 + 2 + 1 — A small gross breach reset every trading band and a cash purchase displaced equities. Trimming bills first avoids a portfolio-wide reset.
