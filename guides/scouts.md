# Twelve trading hypotheses and how to test them

A trading hypothesis makes a prediction about prices, behavior or execution that can fail. Each design below pairs that prediction with a competing explanation. For instance, when bond prices rise at month-end, index demand and a pension fund’s return to target weights can imply the same trade. The strongest test uses dates when their predictions differ.

Treat the thresholds and windows as candidate research settings. Freeze them before evaluation, keep the alternatives in the [trial ledger](../techniques/validation/trial-counts.md) and report results for the controls even when they outperform the proposed rule. The examples provide no estimates of future returns.

Use the [dataset guide](datasets.md) to check timing and coverage. Portfolio comparisons need the same dates, financing assumptions, position limits and execution clock. For spreads, apply costs to each leg and test a partial fill.

## 1. Forward variance around a scheduled event

A calendar spread pairs a short near-dated option with a long later expiry at the same strike. Its apparent volatility discount can come from a single event. Split the sample according to whether earnings occur before the front expiry, between expiries or after both. Use the announcement schedule available when the trade would have been placed.

At a fixed quote time, obtain comparable at-the-money implied volatilities `s1` and `s2` for maturities `T1 < T2` in the same units. The variance rate between expiries is

```text
forward_variance = (T2 × s2² − T1 × s1²) / (T2 − T1)
```

With 30 days at 30% volatility and 60 days at 25%, the forward variance is 0.035 and forward volatility is roughly 18.7%. A negative result calls for a quote, maturity and strike audit. Silently clipping it to zero would manufacture an extreme signal.

**Control.** One version seeks a term premium away from earnings. A second enters before an earnings announcement and exits the next morning. Compare each against its own event-matched controls. Record entry debit at executable prices, the move away from the strike, changes in each leg’s volatility and both exit spreads. A front-month volatility collapse alone cannot establish the calendar’s return. See the [forward-volatility project](https://github.com/ruhaant/Forward-Volatility-Quant-Project) and [calendar spread implementation](https://github.com/scilear/calendar-spread-forward-factor).

## 2. Index dispersion and the missing covariance terms

Dispersion trades compare index volatility with the volatility of its constituents. One implementation sells an index straddle and buys constituent straddles with similar maturities. An equity-only variation uses correlation to decide when to allocate to stock selection. Keep the two experiments separate because only one trades option premiums.

For weights `wᵢ` and matched implied volatilities `sᵢ`, let `A = Σ(wᵢsᵢ)²` and `B = (Σwᵢsᵢ)²`. Under a common pairwise correlation assumption, the implied correlation is `(index_variance − A) / (B − A)`. Dividing index variance by B alone can overstate correlation when the basket is concentrated. For two equal weights, 30% volatility on both stocks and 24% index volatility, the shortcut gives 0.64 while the full expression gives 0.28.

**Control.** Use historical membership, log the omitted index weight and compare against a realized measure with identical weights and membership. Skip a near-zero denominator. For the option package, match dollar sensitivity to a one-point volatility change and keep separate ledgers for delta hedges, earnings gaps and leg execution. Compare a full basket with a liquid subset to expose selection bias. The [dispersion implementation](https://github.com/Aaaaarin/vol-surface-dispersion) is a starting point for checking the estimator.

## 3. Hedge direction in a volatility futures spread

A short position in the nearer volatility future and a long position in the next expiry can retain substantial exposure to shocks. For each contract compute daily dollar changes `d1` and `d2` using yesterday’s price for the very same expiry and the contract multiplier. If portfolio changes are `−d1 + h × d2`, the historical minimum-variance ratio is `cov(d1,d2) / var(d2)`. Reversing the regression estimates a different hedge.

An illustrative estimator uses 60 completed sessions and rolls out of the front contract with ten trading days left. Identify standard monthly expiries from contract metadata. A rule that merely takes the most liquid expiry each month can select a weekly contract. When the market rolls, update both legs’ identities before looking up yesterday’s prices.

**Control.** Compare a one-for-one spread, the unconstrained estimate and the achievable integer hedge after margin checks. For example, an estimated 1.25 ratio becomes four short versus five long contracts only if the account can support both legs through a shock. Track peak margin and residual exposure during the roll and under a missed hedge. A [calendar-spread code example](https://github.com/quantrocket-codeload/calspread) and [term structure research](https://ideas.repec.org/a/cup/jfinqa/v52y2017i06p2461-2490_00.html) provide background.

## 4. Timing a hedge and monetizing it

The entry and exit rules can each determine whether a hedge reduces losses. As an example, require the prior nine-day volatility index to exceed the 30-day index, the volatility-of-volatility index VVIX to exceed both 100 and 108% of its 20-day average, and SPY to close below its 20-day average. Test a put spread with 45–60 days to expiry, buying a put and selling another at a lower strike. Consider closing it when the short end falls below the 30-day index and VVIX declines.

Freeze the trigger using completed closes and price the first eligible hedge after that observation. For each episode record the initial debit, highest executable liquidation value, actual exit proceeds and the risky portfolio’s drawdown during the same interval. The difference between the highest liquidation value and realized proceeds measures how much protection was surrendered during the rebound. The highest value is a diagnostic that uses hindsight.

**Control.** Compare the entry trigger with a static allocation at matched risk. Separately hold entries constant and compare the exit with a fixed holding period and a profit target. Track premiums paid outside crises and time to recover the portfolio’s previous peak. The [insurance assessment](../techniques/validation/risk-objective.md) separates drawdown protection from growth. See [Volatility-of-Volatility Risk](https://ideas.repec.org/a/cup/jfinqa/v54y2019i6p2423-2452_5.html).

## 5. Separating auction pressure from the relief trade

A Treasury dealer may reduce inventory risk before an auction and unwind the hedge afterward. This creates two separate predictions. Measure the morning move into the bid deadline and the subsequent move from a price available after the result. Use the original [auction calendar](https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/auctions_query) and verify the deadline for each event.

One specification covers a morning short around 12:55 Eastern and evaluates a possible long after 13:05. A conditional version requires a morning decline exceeding ten basis points and rejects a further fall exceeding fifteen basis points through 13:05. A price-based filter is a proxy for a weak result. To use the auction yield itself, establish when that result reached the system. Exclude any fill at the same quote used to qualify the trade.

**Control.** Compare actual auction dates with nearby non-auction days and a position matched for Treasury exposure. Then separate immediate price pressure from a [multi-session inventory unwind](../techniques/signals/post-auction-relief.md). A later drift cannot validate a trade that exits the same afternoon. See [Anticipated and Repeated Shocks in Liquid Markets](https://doi.org/10.1093/rfs/hht034).

## 6. Month-end duration demand versus portfolio rebalancing

A bond index extending its duration can induce Treasury purchases regardless of how equities performed. A fixed-weight pension portfolio instead has a reason to sell whichever asset class outperformed. On some month-ends the two hypotheses predict opposite bond trades. Those dates are particularly informative.

Five trading sessions before period end, calculate quarter-to-date total returns for equity and Treasury funds using only completed observations. One candidate eligibility rule requires an absolute return gap of at least five percentage points. Store both the sign and size of the gap. If equities underperformed bonds by seven points, a return to target weights predicts bond selling while duration extension predicts buying.

**Control.** Report quarter-ends separately from other month-ends. Compare matched dates away from month-end and shift the window earlier to detect anticipation. Account for distributions around the first trading day. See the [Treasury calendar trade](../techniques/signals/treasury-flow-cycle.md), [allocation drift](../techniques/signals/allocation-drift.md) and a [practitioner replication discussion](https://www.reddit.com/r/algotrading/comments/1x2owmo/).

## 7. Residual reversal in trading time

A stock can appear cheap relative to its sector simply because the sector moved first. Estimate stock exposures to sector funds over 60 completed days and build a cumulative residual path from the unexplained returns. Compare the same procedure using principal components estimated only from the training data.

Fit `X[t] = a + b × X[t−1] + error[t]` to the residual path. For `0 < b < 1`, the fitted mean is `a/(1−b)` and the half-life is `log(0.5)/log(b)`. A value of 0.9 implies roughly 6.6 **observation intervals**. If each interval represents a fixed dollar volume, the calendar holding period varies with activity. Set volume thresholds from previous observations. Using the final daily volume to form intraday intervals introduces information from the future.

**Control.** Compare equal-volume intervals with calendar intervals using the same eligible stocks, event exclusions and execution delay. Charge the hedge, separate long and short results, and check how much return disappears when the shortest estimated half-lives are removed. Short-lived deviations can vanish before the first fill. See [PCA statistical arbitrage](https://github.com/lucaspaulien/pca-stat-arb). For a competing prediction, the [residual trend design](../techniques/signals/residual-trend.md) tests persistence over a longer horizon.

## 8. When an overnight move exhausts a breakout

Two hypotheses make different predictions after an unusually wide overnight range. The first expects little room for a same-direction breakout because much of a typical day’s range has already occurred. The second expects continuation if the cash market confirms the move with unusually heavy volume. Keep all qualifying mornings in the sample so both predictions can be scored on identical dates.

Record the futures range from 02:00 through 09:29 Eastern as a fraction of the preceding fourteen regular sessions’ average true range. Separately standardize the absolute opening gap by the previous twenty gaps’ standard deviation. A wide overnight range can end near yesterday’s close, so these variables capture different paths.

**Control.** At 09:40, classify opening direction, volume relative to earlier sessions’ first ten minutes and agreement across index markets. Compare continuation and reversal inside each range and gap bucket, including the no-trade cases. Enter only after the last confirming bar is complete. Match scheduled macro mornings separately and verify that futures and exchange-traded fund clocks align. Compare with the simpler [gap alignment technique](../techniques/signals/gap-alignment.md).

## 9. Profitability, dilution and disclosure timing

Start with an accounting-quality rank based on cash flow relative to average assets, leverage and profitability within each sector. The follow-up proposed replacing one profitability measure with a cash-based version, then separately adding changes in share count and asset growth. Keeping those additions separate reveals which change actually alters selection.

Build a small reconciliation table for firms with receivables growth, inventory accumulation and repurchases. A negative cash-flow adjustment for inventory growth must retain that sign. Deducting the signed adjustment again reverses its economic meaning. For a share count that rises from 100 to 110 after split normalization, `1 − current/prior` is −10%. Reconcile large changes against acquisitions and issuance before interpreting them as buybacks.

**Control.** Freeze the industry universe and use filing versions available at the ranking time. Keep turnover, long and short counts and sector exposures matched across variants. Net payout yield measures dividends and repurchases less issuance in cash terms. Compare it with share-count changes on the same filing calendar. See [On the Importance of Measuring Payout Yield](https://www.nber.org/papers/w10651) and [filing-time reconstruction](../techniques/data/filing-time.md).

## 10. Separating a commodity curve signal from its trading vehicle

Calculate carry from contemporaneous unadjusted prices for two identified contracts. For positive prices, one annualized measure is `log(front/next) × 365 / days_between_expiries`. Prices at or below zero require an alternate predefined measure or exclusion. For momentum, use a return history that accounts for each roll. Running the carry formula on back-adjusted prices can erase the very spread being measured.

One version combines cross-sectional scores for carry and twelve-month momentum excluding the last month. Compare carry alone, momentum alone and the combined ranking on an identical universe. Record delivery restrictions, first notice dates and the earliest roll allowed by liquidity. Put a price on each side of the roll and maintain a separate collateral return series.

**Control.** Hold the signal fixed while replacing a commodity fund with a futures implementation, then change the ranking in a separate run. This distinguishes fund borrow costs and tracking effects from the signal itself. Compare the two implementations on the same dates, including periods when a contract is difficult to trade. See [curve carry](../techniques/signals/curve-carry.md) and the [commodity futures study](https://ideas.repec.org/a/inm/ormnsc/v65y2019i2p619-641.html).

## 11. Isolating credit risk with a Treasury hedge

A high-yield bond fund can rise because Treasury yields fell even if corporate credit deteriorated. One proposed rule holds HYG against a Treasury hedge when the HYG to IEF price ratio exceeds its 40-day exponential average. A second uses the hedged return as a credit-stress indicator for equity exposure. Both require testing how much interest-rate exposure remains.

Estimate each leg’s dollar change for a one-basis-point parallel yield move using duration data available on the decision date. If an illustrative $100,000 credit position changes by $40 per basis point and the same Treasury notional changes by $80, the matched short is $50,000. Recalculate after material duration changes and include distributions and borrow charges. A parallel hedge leaves exposure to curve shape, liquidity and changing credit sensitivity.

**Control.** Compare the fixed ratio, duration-matched version and unhedged fund on days when Treasury yields move but credit spreads barely change. Then test whether the residual predicts equity returns after controlling for lagged equity moves. Test the [reverse direction](../techniques/signals/equity-credit-spillover.md) separately, and compare credit trend with [spread reversal](../techniques/signals/credit-residual-reversal.md). See [Credit Spreads and Business Cycle Fluctuations](https://ideas.repec.org/a/aea/aecrev/v102y2012i4p1692-1720.html).

## 12. Gold session returns across two market clocks

An overnight return depends on the clock used to define the session. A gold futures position closed at 08:15 Eastern ends before many scheduled US data releases. An exit at the London morning benchmark or a US gold fund’s opening auction covers a different interval. Predict which interval should carry the return before examining the data.

Specify each benchmark in its own local timezone and convert to UTC for each trading date. A 15:00 London observation normally falls at 10:00 New York time when the cities are five hours apart. During a four-hour offset it falls at 11:00. A fixed 10:05 New York order intended to follow that observation would then arrive 55 minutes early. Use the actual benchmark publication time if the signal requires its value.

**Control.** Partition futures returns into the common holding interval, the period between the London benchmark and the US release window, and the remaining interval through the US fund open. Use the same trade dates across variants and mark early closes, holidays and rolls. Compare drift before costs with a separate implementation that pays the spread at both ends. A fund-only result cannot locate which part of the overnight session contributed the return. See [session calendars](../techniques/signals/session-calendar.md) and [contract identity](../techniques/data/contract-identity.md).
