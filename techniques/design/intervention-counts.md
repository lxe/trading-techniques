# Counting decisions a rule actually changes

Determine whether a proposed rule ever changes a position. Replay an unchanged and modified strategy against the same inputs. Pair decisions by session, instrument, decision timestamp and intent. For an absent decision record a reason such as missing history, a disabled rule or an already flat position. An inner join would lose the very orders a gate suppresses.

## Where the effect disappears

Start with 800 eligible checkpoints. A volatility gate fires 61 times. On 49 of those the strategy was already flat, leaving 12 changed targets. Nine differences round to zero shares and two hit a minimum order value. The single remaining order is rejected for lack of cash. The intervention changed no fills.

Keep one reason per discarded decision and reconcile the counts at every step. Save an example with pre-rounding exposure, final quantity and broker response. Identical performance in this run only shows that the intervention never reached the portfolio. Test the logic on a constructed case large enough to change at least one accepted order.

## Reconciling decisions and fills

Count distinct parent decisions at each stage. Attach child orders and partial fills to their parent. Sum signed executed shares per parent to compare quantities, and keep a separate comparison of prices, costs and timing. Require that every incoming decision either advances or has one recorded reason for stopping. After the first portfolio difference, later target changes can reflect altered cash or holdings. Replay that first decision from the same pre-order snapshot to isolate the direct cause.

## Research value

1 + 3 + 1 + 1 — An unchanged return may mean a filter never reached an order. Stage counts locate the first no-op.

## Project evidence

- [Execution switches that rarely bind](../../cases/sparse.md)
- [Missing intraday activity in historical stress](../../cases/activity.md)

## Related techniques

- [Matching the effective strategy configuration](../design/resolved-baselines.md)
- [Checking which components ran during a stress window](../validation/stress-coverage.md)
- [Profiling the event loop by callback and opportunity](../simulation/callback-budget.md)
- [Reconciling renamed hypotheses across independent research logs](../design/hypothesis-identity.md)
- [Testing whether a second index confirms a breakout](../signals/peer-confirmation.md)
- [Replaying missed entries and clustered data outages](../validation/outage-injection.md)
- [Detecting distinct settings that produce the same return path](../optimization/path-deduplication.md)
