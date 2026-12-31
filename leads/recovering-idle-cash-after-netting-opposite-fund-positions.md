# Recovering idle cash after netting opposite fund positions

**Lead W108**

Small residual bill allocations can disappear below a minimum size. A separate ceiling on total investment can leave more cash unused even when every risky position is already at target.

## Proposed rule

Start with long Treasury and inverse Treasury fund targets, then do the same for broad equity and its inverse. Subtract the smaller weight from each side of a matched pair before enforcing the gross limit. Compare this change alone with a combined version that reduces the residual Treasury bill threshold from 5% to 1% and permits a 98% end-of-day investment ceiling.

## Comparison

Keep intended risky exposures fixed. Compare 97.5%, 98% and 98.5% ceilings. Track the yield actually available on cash, settlement deficits, rejected orders and the funds required for intraday activity. A separate question about negative Treasury intent in a cash-only model did not receive an isolated result.

## Recorded result

Combining netting and a 98% ceiling increased annual growth by 40 basis points in the cash model and 27 in the limited-margin model. A 17-year cash audit reported no funding violations over 14,498 fills. Extending the cash sweep to the two conventional margin models instead cost 10 to 25 basis points per year.

## Research value

3 + 3 + 2 + 1 — The netting-only comparison separates savings on offsetting trades from changes in residual cash. The sign reversal under margin makes the funding model part of the hypothesis.

Reproducibility 1/2 — These are annual growth changes in basis points versus each model’s own original rule. The cash netting-only result is for the Treasury pair. The combined rules also changed reserve settings, so subtraction cannot isolate the ceiling alone.

| Rule | Cash | Limited margin |
| --- | --- | --- |
| Netting only | +2 | +17 |
| Combined 97.5% | +33 | +25 |
| Combined 98% | +40 | +27 |
| Combined 98.5% | +32 | +30 |

## Related techniques

- [Combining opposite index targets before routing the hedge](../techniques/portfolio/opposite-proxy-netting.md)

## Related leads

- [Small residual cash allocations](small-residual-cash-allocations.md)
- [Cash sweep sequencing under a gross limit](cash-sweep-sequencing-under-a-gross-limit.md)
- [Removing a partial idle-cash limit](removing-a-partial-idle-cash-limit.md)
