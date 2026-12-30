# Diagnosing a suspicious backtest

Start with the earliest observation you cannot explain. Save the input version, decision time, order state and account balances at that point. Change one thing in a copy of the replay and compare the first event that differs. A final return can hide two errors that cancel each other out.

If you need a reference trace, the [simulator quick-start](simulator.md) gives exact balances for a two-fill purchase and an exit. The checks below are grouped by where the first unexpected behavior appears.

## Market data

### 1. A minute signal fires exactly one bar early or late

Two feeds may label the same interval differently, or a loader may advance an already normalized timestamp. Supply the same bar twice, once labeled by its 09:30 start and once by its 09:31 end. Both must produce the same completed interval. Give both a three-second delivery delay and query at 09:31:02. If either is available, inspect the [bar clock](../techniques/data/bar-label-normalization.md) and [history cutoff](../techniques/data/history-boundary.md).

### 2. Rebuilding a historical ranking changes old selections

A corrected filing may have overwritten the original value under the same reporting period. Freeze a ranking cutoff, append an amendment received one month later and repeat the query. Compare the selected filing IDs before examining the score. If the earlier rank changes, resolve [filing versions by first availability](../techniques/data/filing-time.md) before selecting a quarter.

### 3. A portfolio liquidates when the data vendor returns fewer rows

The system may treat missing observations as failed investment criteria. Supply 187 usable histories for 200 expected names with a 95% coverage requirement. The rebalance should remain pending. Then supply 195 valid histories with no qualifying investments. Only the second case should invoke the [empty-selection policy](../techniques/data/universe-quorum.md).

## Signal formation

### 4. Overnight futures gains cluster on contract changes

A continuous price series may be converting the gap between maturities into a trading profit. Hold the March future flat at 100 and June flat at 102, then switch the display symbol. With no price movement the gross gain is zero. If the signal sees 2%, trace the [contract IDs on both marks](../techniques/data/contract-identity.md) and separate [curve carry](../techniques/signals/curve-carry.md) from outright returns.

### 5. Opening volume looks unusually accurate at predicting the rest of the day

The denominator may include volume accumulated after the decision. Hold every trade through 09:45 fixed and multiply afternoon volume by ten. A 09:45 signal should remain unchanged. Compare the first fifteen minutes with the [same interval in previous sessions](../techniques/signals/clock-relative-volume.md). Check whether shortened sessions entered the reference sample.

### 6. A calendar trade works only on a narrow set of dates

A predictable cash flow and a broad month-end market move may overlap. Shift the schedule by several open sessions and keep exposure and holding length matched. For Treasury demand, isolate quarter-ends when equity underperformance predicts bond sales but index extension predicts purchases. Those dates distinguish [allocation drift](../techniques/signals/allocation-drift.md) from a [bond calendar effect](../techniques/signals/treasury-flow-cycle.md).

## Order execution

### 7. A partially filled order grows at the next callback

The sizing function may subtract holdings while overlooking the working remainder. Set the target to ten shares, fill four and leave six working. The next decision should submit zero. Cancel the remaining six, confirm cancellation and repeat. Only then should the rule be free to request six. Inspect [partial fills](../techniques/execution/partial-fills.md) and [projected exposure](../techniques/execution/projected-holdings.md).

### 8. A strategy earns money on repeated round trips in a flat market

Check whether purchases received the bid and sales received the ask. Hold the bid at $99.99 and the ask at $100.01. An immediate market buy and sale of 100 shares costs $2 before commissions. A zero loss suggests midpoint fills. A gain suggests reversed [quote sides](../techniques/execution/quote-side-reference.md). Compare the fill ledger with the quoted spread.

### 9. A risk exit leaves a short position larger than before

A position-reduction routine may be applying a sell instruction to both signs. Start with −30 shares and a target of −10. The required order is a purchase of twenty. Repeat with eight shares already covered and twelve still working. Check that the [cover logic](../techniques/execution/short-covers.md) respects signed remainders and cannot turn a reduction into additional exposure.

## Simulation state

### 10. Two implementations report the same ending balance but disagree on trades

A quantity error on one event can cancel a fee or cash error later. Sort both traces by timestamp and event sequence. Compare target, order, fill, fee and cash at the first differing event. Then [rebuild equity independently](../techniques/simulation/ledger-conservation.md) from executions and marks. This can detect an accounting defect shared by both paths even when [differential replay](../techniques/simulation/differential-replay.md) agrees.

### 11. Restarting the simulator creates a second purchase

The snapshot may contain the holdings but omit working orders, processed execution IDs or the last accepted decision. Stop after a partial fill, restore and redeliver that fill. If cash changes twice, inspect idempotency. If a new order appears instead, compare [saved working state](../techniques/simulation/restart-state.md) and pending intent IDs before the next decision.

### 12. A strategy’s answer depends on which candidate ran first

A prepared indicator, order counter or mutable portfolio may survive between evaluations. Run A, then B, then A again in one process and compare A with a fresh process. Repeat in reverse order. If only reused workers differ, test [variant isolation](../techniques/simulation/variant-isolation.md) before attributing the difference to random seeds.

## Portfolio construction

### 13. Two distinct strategies lose diversification when combined

The strategies may use the same risk budget or hold offsetting positions in the same instrument. Compare standalone target quantities with net submitted and filled quantities on the busiest common date. Repeat with independent capital limits. If the loss appears only under shared funding, measure [marginal contribution](../techniques/portfolio/marginal-contribution.md) after [overlapping exposure](../techniques/portfolio/risk-stacking.md) and netting.

### 14. The portfolio exceeds a position cap after normalization

An allocator can clip a weight and then scale it above the cap while redistributing the residual. Request four equal positions with a 20% maximum and no leverage. The total should be 80% with 20% left over. A fully invested result violates a constraint. Check [capped allocation](../techniques/portfolio/capped-weights.md) after each redistribution and after rounding.

### 15. Performance falls abruptly at smaller balances

A fixed commission or whole-contract minimum may make some intended trades disappear. Run the same dates at several capital levels, first allowing fractional sizes and proportional fees, then adding integer lots and commission minimums separately. Count zero-sized targets and rejected orders. A discontinuity in the [capital ladder](../techniques/portfolio/scale-ladder.md) can identify the binding [commission boundary](../techniques/execution/commission-boundaries.md).

## Experiment design

### 16. Both a signal and its opposite beat the baseline

Cash interest, volatility scaling or a common market exposure may explain the advantage. Freeze the clocks, sizing budget and cost model. Invert only the directional signal and compare both with an exposure-matched passive portfolio. Reconcile cash days and turnover. If both results survive, isolate the common component before crediting [directional skill](../techniques/design/inverted-controls.md).

### 17. A new addition improves the portfolio only against an older release

The comparison may include an unrelated change to the starting strategy. Resolve the exact [baseline configuration](../techniques/design/resolved-baselines.md), replay it unmodified and reproduce the original reference score. Apply only the proposed addition. If the apparent gain vanishes, inspect the [intervention count](../techniques/design/intervention-counts.md) and separate the other edits.

### 18. An untouched evaluation period gets better after each review

A date range reused to reject or refine variants has become part of selection. List the dates and metrics visible at every decision. Mark the first time the period affected a change, including a fix made after inspecting losses. Reconstruct the [selection history](../techniques/design/selection-history.md) and reserve a genuinely unseen comparison for the frozen rule.

## Search and optimization

### 19. Thousands of different configurations produce one equity curve

A parameter may be inactive or rounded away, or the evaluator may reuse a score under an incomplete cache key. Select two distant configurations and compare their decoded rules, active features, intended positions and actual fills. Force a fixture across the changed threshold. Use [return-path fingerprints](../techniques/optimization/path-deduplication.md) to group duplicates while keeping the full trial record.

### 20. A fast screen finds many winners that fail in the full account

The screen may omit buying-power competition or the timing of a feature. Replay a stratified sample including candidates the screen rejected. Compare the first differing decision and measure [recall of full-replay winners](../techniques/optimization/screen-recall.md). If losses concentrate on overlapping positions, replace the isolated [overlay approximation](../techniques/optimization/overlay-screen.md) with a shared-capital test.

### 21. The optimizer looks better than random sampling after several restarts

It may have received a larger search budget or inherited favorable parents. Count unique evaluations, duplicates and prior observations available to each arm. Start from the same eligible grid, repeat with several seeds and compare best scores at identical evaluation counts. Report time separately if evaluations vary in cost. See the [equal-budget comparison](../techniques/optimization/equal-budget-search.md).

## Performance validation

### 22. A crisis replay shows little damage and almost no failed orders

The active strategy may never have run. For each component count scheduled checkpoints, usable feature windows, triggers, order attempts and fills. Remove the component explicitly and compare results. If they match, replay a fixture with a known trigger to separate a missing minute feed from valid inactivity. Use the [stress coverage audit](../techniques/validation/stress-coverage.md).

### 23. A component looks safe because its worst days offset elsewhere

Account-level rankings can hide reliance on one component’s exceptional day. Rank profitable dates within each component, replace its largest return with zero and preserve the others’ contributions. Compare with removing the portfolio’s best day. If the verdict changes, examine [component-level dependence](../techniques/validation/best-day-deletion.md) and group neighboring dates into [crisis episodes](../techniques/validation/event-concentration.md).

### 24. The confidence interval changes dramatically when the same baseline is copied

Independent resampling can compare one strategy’s rebound with the other’s selloff. Pass identical nonconstant return series as candidate and baseline. Every defined difference must be zero. If it varies, use the [same block indices](../techniques/validation/paired-bootstrap.md) for both paths and their benchmark. For the real comparison, repeat at several block lengths to test sensitivity to clustered losses.
