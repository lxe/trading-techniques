# Reproducing execution bugs in a trading simulator

A backtest can survive much higher fees and still buy the same position twice. In one execution review, the first purchase of 382 shares was still waiting for a fill when the next scheduled decision requested another 382. Both filled. A strategy targeting $38,200 at $100 a share acquired $76,400.

These failures came from adversarial reviews of a multi-strategy simulator. The examples use simplified accounts. Each regression can run against a fake broker with a clock the test controls. A useful broker fixture lets the test change the order ticket, deliver an execution report and update the holdings snapshot independently. Run the strategy’s regular decision and emergency checks between those changes. The event order often matters more than the price path.

## Run the regression cases

Run `python3 examples/execution/benchmark.py demo` from the repository root. Each of the fifteen exercises runs a defective routine and a repair against the same synthetic events. Check intermediate order quantities, holdings and cash before comparing final balances.

For a blind repair exercise, use the [benchmark instructions](../examples/execution/README.md) in `examples/execution/README.md`. Give the agent only the exported task directory. Keep the grader, other traces and reference repair separate. Run untrusted submissions in an isolated environment. The grader itself executes Python with the operator’s permissions.

## Fix index by failure mechanism

The initial audit series covered three destruction audits and fifteen distinct execution reviews. The subsequent [release audit guide](release-audit.md) covers later fixes. The destruction audits changed assumptions such as delays, prices and costs. The execution reviews changed what the strategy could observe between broker events. All fifteen execution reviews found failures in the drafts examined. The index groups related failures so that a developer can reuse one fixture across versions.

**Recorded** means the cited history describes a change or replay. **Fixture** means a regression case exists for the stated boundary. **Open** identifies a stronger condition still requiring verification. **Proposed** denotes a test or implementation choice for the reader’s simulator. A single passing fixture cannot certify the other event sequences in a row.

| Failure mechanism | Repair or diagnostic | Regression boundary and evidence |
|---|---|---|
| Repeated entry, liquidation or fill attribution | [Reserve before submission](../techniques/execution/partial-fills.md) and [vary broker delivery order](../techniques/validation/broker-event-order.md). | **Fixture** for callbacks inside submission and fills preceding holdings. **Open** when a broker accepts an invisible request for longer than the retry timer. |
| Rejection loops and stranded protective exits | [Keep the exit instruction separate from each retry](../techniques/execution/protective-retries.md). | **Fixture** for synchronous rejection and later retries. **Proposed** cross-check with an intentional cancellation, a stronger exit and an unrelated symbol. |
| Opposing orders, pending-only positions and gross limits | [Bound possible fills by direction](../techniques/execution/pending-exposure.md) and [split reversals at zero](../techniques/execution/short-covers.md). | **Fixture** for opposing orders, missing marks and protective covers. **Open** for a newly discovered buy on an otherwise absent instrument until every sweep checks it. |
| Anticipated sale proceeds, delayed rotation and failed funding | [Accumulate planned trims](../techniques/execution/projected-holdings.md), then [recheck deferred decisions](../techniques/execution/deferred-rebalance.md). | **Fixture** for failed sales, delayed replacements and a crash before release. Check both total and strategy-specific limits. |
| Turnover tolerances suppressing risk cuts | [Prioritize required reductions](../techniques/execution/risk-cuts.md) and [reconcile quantity errors](../techniques/execution/aggregate-reconciliation.md). | **Recorded** priority changes. **Fixture** for tiny exits, aggregate excess, reallocations and partial short covers. |
| Restart loses an allocation or exit | [Preserve ownership](../techniques/execution/symbol-ownership.md) and [restore orders and indicators](../techniques/simulation/restart-state.md). | **Recorded** distinct core and intraday instruments, recovery across all intraday symbols and a twenty-session history refill. Test every instrument and every exit state. |
| Data loss releases protection | [Require confirmation before releasing risk](../techniques/execution/risk-release.md) and [check the available sector set](../techniques/signals/correlation-brake.md). | **Fixture** for a saved crash, missing close, weekend decline and partial sectors. **Proposed** fresh-start test with neither a valid signal nor saved protection. |
| Missing history becomes a valid allocation | [Distinguish incomplete inputs from a valid empty selection](../techniques/data/universe-quorum.md). | **Fixture** for insufficient bars and partial membership. Repeat after saving an incomplete result and before the first scheduled sale. |
| Different clocks, price scales and instrument identities | [Align historical inputs](../techniques/data/history-boundary.md), [migrate proxies](../techniques/execution/instrument-migration.md) and [rebase open orders](../techniques/execution/split-open-orders.md). | **Fixture** for mismatched intervals, stale quotes, instrument switches and a reverse split. **Open** for all combinations of adjusted history and executable raw units. |
| A pre-close estimate replaces the official close | [Finalize each session after reconciliation](../techniques/validation/session-finalization.md) and [rebuild balances independently](../techniques/simulation/ledger-conservation.md). | **Fixture** for a missing official bar. **Proposed** replay with year-end fills delivered in the next accounting period. |
| A profitable backtest depends on execution assumptions | [Separate component effects](../techniques/portfolio/marginal-contribution.md), [perturb the clock](../techniques/validation/decision-clock-shifts.md) and [stress trading costs](../techniques/execution/cost-ladder.md). | **Recorded** comparisons under cost, timing and parameter changes. **Proposed** whole-share replay at each tested balance with the same event schedule. |

The examples below pair the observed failures with assertions to run against a new implementation.

## An accepted order becomes invisible

**Failure.** A strategy tried to sell its 100 shares. The broker accepted the sale but returned no ticket, and the order was temporarily absent from open orders. Two minutes later, the strategy tried again. Both sales completed and the account ended short 100 shares.

**Open case.** The recorded two-minute cooldown still permits a retry while the first order may be live. A [failed broker query](../techniques/execution/broker-query-failure.md) leaves the order state unresolved.

**Proposed repair.** Record a client order ID and reserve the requested quantity before calling the broker. The call itself may deliver a callback before returning. If acknowledgement fails, preserve the unresolved request. Query recent executions as well as open orders because a successful fill can disappear from the open list. A retry timer can schedule another check. Its expiry supplies no evidence that the first sale failed.

**Regression.** Accept the first order and suppress both the ticket and visibility for three minutes. Trigger repeated checks, then reveal the fill. Require one sale and a flat position. Repeat with a definitive rejection and require the exit to resume. This second case detects fixes that prevent duplicates by disabling all retries. See [order recovery during delayed callbacks](../techniques/execution/partial-fills.md).

## The fill record advances before holdings

**Failure.** An order to sell 100 shares reports 40 sold while the position snapshot still shows 100. Subtracting the 60 still working makes 40 appear available. A second sale of those 40 leaves the account short when both orders finish.

Track how many executions the holdings snapshot already includes. If the broker supplies a reliable sequence boundary, apply later fills to the snapshot before counting remaining orders. Without that boundary, reconcile the conflicting records before releasing a replacement. A second copy of a cumulative fill report must have zero effect.

**Regression.** Hold the position feed at 100 and send cumulative fills of 40, 40 and 75. Expect increments of 40, zero and 35. When holdings catch up, 25 shares remain with 25 still working. Confirm cancellation of those 25 and check that a replacement for exactly 25 can proceed.

Repeat after a one-for-two reverse split just after the first 40 sell. In new units the original request is 50 shares, 20 have sold and 30 remain working against 30 held. Mixing the old fill of 40 with the new request of 50 creates a false shortage of 20. [Rebase every outstanding quantity](../techniques/execution/split-open-orders.md) and replay the split twice to check that conversion happens only once.

## A pending sale finances a purchase

**Failure.** An account holds $96,000 in a reserve fund and $4,000 in cash. The simulator requests a $30,000 reserve sale and immediately permits a $30,000 purchase. If only the buy fills, holdings reach $126,000 and cash falls to −$26,000 before fees. A successful afternoon liquidation can erase the entire excursion from a closing cash report.

Keep the desired allocation separate from the available funding. A working sale reduces the amount the strategy still needs to sell. It releases spending power only when the account model recognizes the proceeds. Recheck prices and funding when the purchase resumes.

**Regression.** Delay the sale, fill part of it and cancel the balance. Check every event’s cash balance, pending proceeds and remaining purchase need. Repeat with a second funding request. A planned $15,000 sale plus another $500 requirement should produce a total sale of $15,500. Replacing the original plan with a $500 sale silently starves the purchase. See [reserve targets](../techniques/execution/projected-holdings.md) and [settled funds](../techniques/execution/settlement-replay.md).

## A protective ceiling creates a new purchase

**Failure.** An unfilled order for 292 shares was canceled during a market decline. The emergency limit had fallen to 150 shares. On cancellation acknowledgement, a deferred handler interpreted 150 as the desired holding and bought that quantity into a flat account.

For a long position, a reduction-only action can retain at most the smaller of confirmed holdings and the new ceiling. Cancel conflicting purchases and keep the protection active through any late fills. Apply ordinary turnover limits only after identifying mandatory reductions. A $500 minimum adjustment can suppress twelve $400 reductions, leaving $4,800 of unwanted exposure.

**Regression.** Start flat with the purchase pending. Confirm cancellation and require no new buy. Then let 190 shares fill before cancellation completes. With a 150-share cap, the required sale is 40. Deliver the late report twice and require a single reduction. Mirror the test with a short position because a purchase that closes a short reduces risk. See [protective reductions](../techniques/execution/risk-cuts.md) and [short covers](../techniques/execution/short-covers.md).

## A restart loses ownership of an exit

**Failure.** A long-term strategy owns 100 shares and an intraday strategy has sold 80 against it. The broker reports 20. Assigning all 20 to the long-term strategy during recovery loses the instruction to buy back 80 before the close. If the positions exactly offset, the symbol can disappear from broker holdings altogether.

Track holdings by owner and reconcile their sum to the broker. Where the strategies use disjoint instruments, recovery must check the complete instrument set. One implementation added an inverse fund for intraday trades but still recognized only the original fund on restart. It treated the inverse fund’s working exit as someone else’s order and submitted another sale.

**Regression.** Restart each instrument with an open exit, a partial fill, a partial fill followed by cancellation and a completed fill awaiting its callback. Run both owners’ reconciliation routines in each order. Require the same remaining exposure and no duplicate sales. See [ownership in a netted account](../techniques/execution/symbol-ownership.md).

## An empty history becomes a liquidation signal

**Failure.** A monthly stock selector received an empty history response, recorded zero winners and marked the month complete. The account sold the existing basket. Restoring the feed later did nothing because the saved month prevented another selection.

Represent an incomplete query, a valid empty ranking and a completed selection as separate states. Persist the completion date only with a valid result. Every path that can sell the basket needs the same readiness check, including scheduled callbacks and restart recovery. A known emergency limit can remain active while fresh rankings are unavailable.

**Regression.** Begin with two existing positions and a partial universe of four stocks where ten are required. Run scheduled sells, restart, restore the full universe and retry. Require both original holdings to survive until a valid selection. Then supply complete data where no stock qualifies. The strategy should liquidate exactly once and commit the month. See [universe coverage](../techniques/data/universe-quorum.md) and [restoring pending state](../techniques/simulation/restart-state.md).

## Thousands of fills hide an inactive strategy

A historical stress run recorded 3,480 fills while its intraday component recorded zero entries and zero exits. All the fills came from daily strategies. The minute archive began after the stress period. After the archive was extended and an older ticker mapping restored, the corresponding run recorded 543 intraday entries and 543 exits.

Record requested sessions, available bars, ready indicators, eligible decisions, submissions and fills per component. Start a regression with the minute feed withheld while daily bars remain available. The report should identify missing coverage even though the account traded. Restore the feed and verify a known active session, then run a deliberately daily-only control. Zero activity is expected only in the disabled component or when valid observations establish that no opportunity qualified. [Stress coverage checks](../techniques/validation/stress-coverage.md) distinguish these cases before a performance comparison.

## Rejections, reversals and delayed funding

A retry policy has two failure modes. Calling the broker recursively from its rejection handler can generate orders without bound. Counting attempts against a symbol forever can leave a later emergency exit disabled. The reviewed tests covered both repeated rejection and reactivation after a delay. The [retry procedure](../techniques/execution/protective-retries.md) adds a separate identity for each instruction, so the test can tell a new emergency from the next attempt at the old trim.

**Regression.** Hold 190 shares and reject three attempts to reduce to 170. Repeat the last rejection callback and send an intentional cancellation for a different order. The recorded rejection count should remain three. Change the maximum holding to zero and verify the stronger instruction remains actionable under a bounded retry policy. Repeat with a rejected sale of 100 shares on the way to a target of −50. The next order must still close the long position before a new short can be considered.

A pending stock rotation can violate a component limit while the account passes its total limit. One review observed 20% of equity still invested in outgoing stocks and another 24% in replacements. The intended allocation was 24.375%. An account-wide gross check passed at 96.4%.

**Regression.** Freeze a replacement purchase while the sale of the old asset is pending. At release, [recompute all remaining budgets](../techniques/execution/deferred-rebalance.md) using confirmed holdings. Reject the sale, then allow it, then let it complete after the market reference goes stale. Verify the strategy eventually uses the funds on valid inputs, refuses an expired signal and does not spend the same proceeds twice. Repeat with a 15:55 buy signal and a 15:56 crash before release, including a symbol with only a working purchase and zero reported shares.

## Position limits between fills

A portfolio can be within limits after netting all requests while a single execution would create a prohibited position. With 100 shares held, a working buy of 100 and a working sale of 100, holdings can range from zero to 200. A second sale of 100 expands the lower bound to −100. The [directional reservation calculation](../techniques/execution/pending-exposure.md) keeps both ends visible until cancellation or execution.

**Regression.** Start with $80,000 invested against $100,000 of equity and a 100% gross ceiling. Let the broker accept two $13,500 orders while hiding the first ticket. The first reservation alone leaves $6,500 before fees. The second order cannot fit. Next, remove the quote for a pending purchase and verify that a reserve sweep cannot use the capacity it occupies. Record unresolved positions even if the symbol temporarily disappears from the security lookup.

Price changes can create a breach without another order. In a simplified fixture, hold $96,000 of core assets and a $75,600 short against $100,000 equity. If only the short rises by 2%, the loss is $1,512. Gross becomes $173,112 divided by $98,488, or about 175.77%. A 175% limit that passed at entry has now failed. [Reprice the entire account at the same instant](../techniques/validation/synchronized-adverse-excursion.md), log the first breach and measure time to recovery. An eventual successful sale cannot establish continuous compliance.

## Session boundaries and missing observations

A provisional mark can drive an intraday decision without qualifying as a confirmed close. A historical year-end review marked 960 shares at 15:55 and missed a final $0.10 decline. The account statement overstated equity by $96. [Keep separate decision and statement records](../techniques/validation/session-finalization.md). Withhold the closing bar, then deliver a fill after the reporting job. Require the statement to remain provisional or be corrected, with the earlier decision unchanged.

| Input boundary | Regression fixture and expected behavior | Evidence |
|---|---|---|
| Opening reset and prior volatility | Start the exchange session at 09:30 Eastern. Move the reset to 09:35 in a deliberately broken replay. Check the first five minutes of volume, highs and lows. Withhold yesterday’s volatility index and supply only a same-day value. A prior-session gate cannot use it. | **Recorded** opening reset and prior-session design. **Open** if an undated default can authorize entry. See [bar labels](../techniques/data/bar-label-normalization.md) and [history eligibility](../techniques/data/history-boundary.md). |
| Fallback prices | Withhold a stock’s 11:00 update and offer its previous close to the fallback seller. Keep the reduction pending. Supply a fresh mark a minute later and require a retry. Check the same rule on reserve sales and the first eligible gold observation. | **Fixture** for stale stock bars. Extend the [freshness check](../techniques/data/market-cache-freshness.md) to every fallback path. |
| Market beta after missing data | Give a stock and index the same price path, then omit Tuesday’s stock close. Pair Monday-to-Wednesday with Monday-to-Wednesday for both, or exclude the interval from a daily-only fit. Pairing the stock move with Tuesday-to-Wednesday corrupts the estimate. | **Fixture** for aligning both endpoints. With nonconstant matched returns the [market beta](../techniques/signals/residual-trend.md) should remain one. |
| Proxy conversion | Supply spot prices of $100 at midnight and $120 near the fund’s $60 observation. A synchronized conversion uses 0.50. Test 300 and 301 seconds of skew against a 300-second allowance, then remove the overlap entirely. | **Fixture** for rejecting mismatched times. During [instrument migration](../techniques/execution/instrument-migration.md), never compare a raw spot observation to a fund-only rolling mean. |
| Splits outside trading hours | Inject a two-for-one split at 08:00 before any regular-session filter. Convert a 100-share holding to 200 shares, rebase working orders and test that the price halving alone cannot trigger a crash. | **Fixture** for order units. **Open** for strategy buffers that mix [raw and adjusted prices](../techniques/data/raw-action-accounting.md). |
| Overnight protection | Replay a Friday 00:00 UTC observation during a week when New York is five hours behind. It belongs to Thursday local time. Drop the spot price over the weekend while the proxy market is closed, then restart before the scheduled save. | **Fixture** for persisting a protective instruction immediately. Check the first eligible [risk reduction](../techniques/execution/risk-release.md) after reopening. |
| Missing recovery data | Restore an active 15% cap with 199 of 200 required observations and a current allocation of 25%. Repeat with all 200 observations, then remove Friday’s confirmation and offer Thursday’s close on Monday. | **Fixture** for keeping the old limit active while [rebuilding state](../techniques/simulation/restart-state.md). A historical close must use its own historical threshold. |
| Sector coverage | Remove one, three and four histories from a nine-sector stress measure. At six valid sectors the recorded rule can still compute. At five it retains the previous multiplier. Restart with a saved zero. | **Recorded** fallback for the [sector correlation rule](../techniques/signals/correlation-brake.md). **Proposed** separate first-start policy when no previous observation exists. |

## Contract, broker and account boundaries

The retrospective described several failures outside the strategy’s signal code. The following tests exercise those integration points without connecting to a broker. Account restrictions are simulation inputs. The results apply to the tested configuration.

| Boundary | Recorded response | Proposed regression and technique |
|---|---|---|
| Contract substitution | Size against logical exposure while retaining the executable contract identity. | Three contracts priced at 112 with a $1,000 multiplier represent $336,000. At an $80 reference price the logical 4,200-share target is full. Require no second purchase and close exactly three contracts of the held expiry. Remove the reference quote and block a duplicate entry. See [contract identity](../techniques/data/contract-identity.md) and [proxy exposure](../techniques/execution/instrument-migration.md). |
| Opening quotes | The adapter retained quote time on tight markets and selected a trade fallback for quoted spreads above 50 basis points. | Test 49, 50 and 51 basis points with independent quote and trade timestamps. Reject an expired fallback and label any synthetic two-sided quote. A single trade cannot establish zero execution spread. See [quote selection](../techniques/execution/quote-side-reference.md). |
| Competing broker sessions | The review recommended distinct connection identities for trading and monitoring and explicit handling of another login. | **Proposed** mock a second connection that disconnects the writer after acceptance but before acknowledgement. Reconnect under a distinct ID, recover open orders and executions, and prove only one writer can resume. Keep the [order identity](../techniques/execution/partial-fills.md) stable across [recovery](../techniques/simulation/restart-state.md). |
| Restricted proceeds | The cash configuration selected an explicit cash model and tracked same-day purchases across restarts. A separate test excluded reserved short-sale proceeds from the sweep. | With 90 held and 35 bought today, permit at most 55 immediate sales under this conservative policy. Retry the balance after the settlement boundary. Run an independent [settlement replay](../techniques/execution/settlement-replay.md), including a nontrading day, and check [cash funding](../techniques/portfolio/cash-funding.md) separately. |
| Historical bar coverage | The minute archive was extended and an older instrument alias restored. A separate repair saved and refilled twenty prior sessions of checkpoint moves. | Restart with one missing checkpoint and compare with uninterrupted [warmup](../techniques/cloud/checkpoint-warmup.md). Run with missing minutes, with valid minutes and with intraday execution explicitly disabled. Read [participation counts](../techniques/validation/stress-coverage.md) for each configuration. |
| Deployment artifacts | The strategy was split into modules below the project’s file-size budget. | Count encoded bytes, omit a dependency and change one module after compilation. A [build manifest](../techniques/cloud/build-manifest.md) should detect either mismatch before attributing a result to the intended source. |

The [settlement replay](../techniques/execution/settlement-replay.md) and [restart procedure](../techniques/simulation/restart-state.md) document specific tests. To probe other account assumptions, hold the orders constant while changing instrument eligibility, cash segments, borrow charges and dividend treatment separately. Compare [individual lots](../techniques/tax/lot-replay.md) and [funding costs](../techniques/execution/cost-ladder.md) before comparing aggregate returns. A simulated policy or historical fee schedule cannot establish current broker permissions.

## Research checks that exposed execution assumptions

The three destruction audits measured performance under controlled changes. Use each comparison to specify a failure fixture before tuning another strategy.

| Historical observation | Regression to keep |
|---|---|
| The first stress audit tested 54 parameter changes. At triple costs and five minutes of delay, combined Sharpe was 1.64 versus 1.73 for daily trading alone. The harness used fractional intraday returns. | [Remove the intraday component](../techniques/portfolio/marginal-contribution.md) at identical costs. Repeat with whole quantities and preserve the difference between a [capital proxy and a replay](../techniques/validation/constant-capital-proxy.md). |
| The second audit tested 44 changes and reported seven days affected by integer shares. Sharpe under the intraday stress fell from 1.74 to 1.56 with another day of daily signal delay. | For a $4,000 share and a $3,600 allocation, report the zero-share executable result separately from a desired 0.9 shares. Recheck [the parameter neighborhood](../techniques/validation/threshold-neighborhood.md), [capital scale](../techniques/portfolio/scale-ladder.md) and [decision timing](../techniques/validation/decision-clock-shifts.md) independently. |
| The third audit tested 48 changes and reported no negative-cash days. The execution review found a temporary balance of −$34,600. | Replay delayed sales and inspect [cash at every event](../techniques/simulation/ledger-conservation.md). Record minimum intraday cash alongside closing cash and [report feasibility separately](../techniques/design/separate-verdicts.md). |

The later retrospective grouped failed searches by what they added to an existing portfolio. These are **proposed retests** for new systems. The historical rejections apply to the tested combinations.

- **Macro and volatility filters.** Log exposure after each multiplier. If the same 0.60 limit is applied twice, only 0.36 remains. [Remove the second application](../techniques/portfolio/risk-stacking.md) before attributing lower risk to another indicator.
- **Reserve-funded pullbacks.** Replay the trade alone and again after all other purchases reserve capital. Compare [available allocations](../techniques/portfolio/inactive-budget.md) and actual funded trades. A profitable [low-close signal](../techniques/signals/range-position.md) may add no trades.
- **Crisis and calendar overlays.** [Exclude one crisis at a time](../techniques/validation/event-concentration.md), then [delete the strongest paired days](../techniques/validation/best-day-deletion.md). One historical comparison attributed 84.9% of its validation advantage to two sessions. Simulate a [missed submission](../techniques/validation/outage-injection.md) on each date to measure the operational dependency.
- **Additional breakout markets.** Give the new and incumbent markets one shared limit. Record which existing orders disappear when the second market trades. Compare [breakout participation](../techniques/signals/checkpoint-breakout.md) at the original checkpoints and after a delay.
- **Stock ranking changes.** Freeze the dated universe and compare one change to [market-adjusted ranking](../techniques/signals/residual-trend.md) at a time. Count [actual substitutions](../techniques/design/intervention-counts.md), then repeat with an inverted score.
- **Crypto, metals and cross-asset rotation.** Admit instruments only after sufficient observations existed on that date. Run a [universe comparison](../techniques/validation/universe-ablations.md) and [inverted controls](../techniques/design/inverted-controls.md) at the same risk and costs.
- **Leverage, trading frequency and turnover.** Keep sizing and clock changes separate. Charge both reserve trades as well as entry and exit. [Double and triple costs](../techniques/execution/cost-ladder.md) before comparing leverage at [matched risk](../techniques/portfolio/scaled-incumbent.md).

Finally, preserve the set of candidates available at each decision. After thousands of comparisons the late evaluation period was reclassified as validation. Reconstruct [selection history](../techniques/design/selection-history.md), separate [trials from reruns](../techniques/validation/trial-counts.md), vary the assumed [dispersion of trial Sharpe ratios](../techniques/validation/deflated-sharpe.md) and measure [rank stability across time blocks](../techniques/validation/selection-ranks.md). The separation between a strategy finding and an execution defect matters here. A candidate that earned money with a duplicate fill joins the implementation regression suite. Its original return cannot demonstrate a signal advantage.

## Reproducing the input and build environment

When stress results change after a data extension, test [feed precedence](../techniques/data/feed-precedence.md) on an overlapping session and [stage complete monthly files](../techniques/data/monthly-parquet-staging.md) under a [download manifest](../techniques/data/vendor-download-manifest.md). Change the input order and require the same selected observations. Compare a [prepared replay](../techniques/optimization/prepared-replay.md) with a slow [event-level reference](../techniques/simulation/differential-replay.md) before timing the faster path. Record the strategy and dependencies actually packaged. A faster run that drops a session or a callback belongs in the failure log.
