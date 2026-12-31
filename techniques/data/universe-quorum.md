# Distinguishing an empty selection from missing data

A rebalance should act on an empty selection only after establishing that the strategy had enough data to make that selection. Start from the expected membership as known at the decision time. The symbols a vendor happened to return cannot define this denominator.

## Check coverage before applying investment rules

Let N be the expected number of distinct constituents. Count only members with all mandatory observations available by the cutoff, sufficient completed history and valid ranking inputs. Test any benchmark separately. With a required fraction q, the minimum count is `ceil(q × N)`. An unknown membership file fails the check. A verified zero-member universe needs its own explicit policy.

For a hypothetical 200 constituents and a 95% requirement, at least 190 must qualify. A response with 193 distinct members and six short histories supplies 187. Duplicate rows add nothing. On retry, 195 valid histories meet the rule if the benchmark is also ready. A subsequent profitability screen may leave only 18 companies or none at all.

## Persist one outcome per rebalance

Use a stable key such as strategy version and scheduled rebalance date. Persist the attempt time, data snapshot, counts and state.

| Outcome | Simulator action |
|---|---|
| Incomplete input | Keep the existing target under this example policy, schedule a retry and leave the rebalance pending. Continue independent risk exits. |
| Complete input and empty selection | Apply the declared empty-selection rule, such as moving to cash, and record a valid decision. |
| Complete input and selected names | Persist the accepted weights and order intents under the rebalance key. |
| Retry deadline passed | Mark the rebalance missed and record the prescribed fallback. Never backdate a later fill. |

Specify whether retry decisions may use newly available inputs. If they do, recompute at the retry clock and record the new effective time. Restart between target acceptance and order submission. Reconcile existing orders and fills by intent ID before submitting any remaining quantity.

## Research value

2 + 2 + 1 + 1 — A statistic computed from too few survivors can change the portfolio just as coverage fails.

Reproducibility 2/2 — Run `python3 examples/execution/benchmark.py demo` and inspect `monthly_selection`. It compares a defect and its repair on synthetic events.

## Project evidence

- [Market residual ranking and a second factor](../../cases/ranking.md)
- [Out-of-order fills and incomplete restoration](../../cases/callbacks.md)

## Related techniques

- [Detecting index membership collisions between annual snapshots](../data/index-migrations.md)
- [Auditing the first observable filing](../data/filing-time.md)
- [Rebuilding rolling indicators and pending risk state](../simulation/restart-state.md)
- [Advancing historical universe records with monotone cursors](../simulation/universe-date-cursor.md)
- [Scaling within-industry reversal trades by market stress](../signals/industry-liquidity-reversal.md)
