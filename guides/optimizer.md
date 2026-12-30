# Comparing genetic search with uniform sampling in a trading simulator

A genetic optimizer found 123 settings with positive scores in 36,864 evaluations of an intraday breakout strategy. Uniform sampling found two with the same budget. When all 73,728 settings were replayed inside the account that had to fund the trades, **none improved growth without increasing at least one measure of risk in at least one comparison**.

The experiment separated two questions. How efficiently could a search find settings favored by its objective? Would any of those settings improve the complete account? Changing the objective in a second search narrowed that gap, but the results still fell short of the evidence needed to replace the original strategy.

## What one evaluation simulated

The first search used 2020–2024 data for two exchange-traded funds, SPY and QQQ. At half-hour checkpoints beginning at 10:00 Eastern, the strategy compared each price with a band around the opening price and previous close. The band width came from the average absolute move since the open at the same checkpoint on earlier sessions. The simulator averaged available estimates over 10, 14 and 20 prior observations. A long breakout had to clear both the upper band and the session’s volume-weighted average price. A short had to fall below both lower boundaries.

The fast evaluator prepared price, band, volume-weighted price and delayed execution observations once for each clock offset. Each trial then applied a small set of rules to those observations. The original settings and legal alternatives were as follows.

| Parameter | Original | Values searched |
|---|---:|---|
| Minutes added to the checkpoint clock | 0 | 0 through 5 |
| First-hour range ceiling in average true range units | 0.80 | 0.55 through 1.10 by 0.05 |
| Time after which the range ceiling applies, Eastern | 10:35 | 10:29, 10:35, 11:05, 11:35 |
| Exit buffer in units of estimated checkpoint movement | 0.30 | 0 through 0.60 by 0.05 |
| Daily entries per direction and instrument | 1 | 1 or 2 |
| Suppress new entries at lunch and late in the session | Yes | Yes or no |
| QQQ share of the risk budget | 75% | 50% through 85% by five percentage points |
| Minimum estimated checkpoint movement | 0 | 0 through 0.4% by 0.1 percentage point |

The first-hour range became observable at 10:30. The timing parameter controlled when the filter started restricting new entries. Moving a checkpoint changed which observations generated the signal. Delaying a fill changed the execution observation after that decision.

The screen used a fixed $100,000 reference amount. For each instrument it divided 1.6% times that instrument’s risk share by measured daily volatility, capping the resulting position fraction at 90%. It converted that dollar target to whole shares at the delayed execution price. This convention allows a dollar target to translate into different quantities at execution. It cannot establish that a share quantity chosen earlier would have been affordable. Orders incurred a half-cent spread allowance per share, additional slippage and a commission of half a cent per share with a $1 minimum and a 1% traded-value cap.

## Keeping the search budgets equal

The eight parameter lists contained 599,040 possible combinations. Encode a proposal by the eight integer positions in those lists. Reserve the original combination before drawing proposals. Keep a shared set of evaluated tuples across both methods and import earlier draws on each restart. A repeated tuple gets redrawn without consuming another evaluation. Different settings can still produce identical trading histories. Across eight searches, 73,728 distinct tuples produced 73,651 distinguishable pairs of normal and stressed daily return paths after rounding returns to ten decimal places.

Each search ran 24 generations of 192 adaptive and 192 uniform proposals. The first generation sampled both groups uniformly. After that the uniform group continued to draw unused tuples. The adaptive group used the following procedure.

1. Rank earlier adaptive proposals by score and keep up to 64 distinct return paths. Some restarts also limited the pool to four representatives per group of similar timing and buffer settings.
2. Draw three pool ranks with replacement and take the best. Repeat independently for a second parent. For each parameter, flip a fair coin to choose its parent.
3. Mutate each inherited parameter with 18% probability. A mutation drew a new legal value 45% of the time. Otherwise it moved one index up or down with wraparound. A redraw could leave the value unchanged, while moving down from the first value could jump to the last.
4. Replace breeding with a fresh uniform proposal 20% of the time. Every six generations, widen exploration if fewer than 70% of adaptive proposals produced new paths, the best score improved by less than 0.001, or uniform sampling led. The wider setting used 50% fresh draws and 35% mutation per coordinate.

Uniform candidates never supplied parents. They did influence how aggressively the adaptive search explored. The comparison measures the two procedures under that shared protocol. The eight runs also drew from a progressively depleted grid. The first run alone supplied 97 of the 123 positive adaptive scores, and the final four runs supplied none.

## The isolated strategy score

Each trial ran twice. Normal execution used one minute of delay and one basis point of additional slippage. Stress used two minutes and two basis points. A basis point equals 0.01%. Compare each trial with the unchanged strategy under the same conditions.

Let G and S be the changes in mean daily log return times 252 under normal and stressed execution. For each year, average the two daily log-return differences, take the mean for the year and multiply by 252. Let Q be the lower quartile of these annual values.

Under normal execution, measure increases in annualized volatility V, peak-to-trough loss D, mean daily loss in the worst 5% of sessions T, and annual one-way turnover U. Express returns and risks as decimal fractions. Only positive increases incur penalties.

```text
score = 0.35 G + 0.35 S + 0.30 Q
        − max(V, 0) − 0.5 max(D, 0)
        − 10 max(T, 0) − 0.00005 max(U, 0)
```

The first run’s leader appeared in generation five. Its normal and stressed growth increments were 0.01261 and 0.01344. The tail-loss penalty consumed 0.00256, leaving a score of 0.00676 after the other terms. The separate arithmetic advantage averaged 0.517 basis points per day. Removing the five best days reduced that advantage to 0.046. A later diagnostic period averaged −0.110. The archived trial summary retained the score but omitted Q, so the summary alone cannot independently reconstruct every score term.

## Replaying the whole account

The next test placed every setting in the portfolio with its other holdings, cash constraints, integer shares and competing orders. Each had to beat an unchanged portfolio at $100,000 and $1 million under both normal and doubled costs. In each of those four comparisons, growth had to increase while volatility, drawdown magnitude and average loss on the worst 5% of days could stay level or decline.

Exactly 1,808 settings improved growth in all four cases. Every one of them increased volatility in at least one case. A weighted score allows enough growth to offset a risk penalty. These acceptance rules forbid that trade.

## Changing the objective and the search

A second search used the whole account for selection on 2020–2023. For each of the four cases, start with the annualized log-growth difference. Subtract the same volatility, drawdown and tail penalties as above. Replace the turnover penalty with one fifth of the magnitude of the worst negative calendar-year log-growth difference. Rank each candidate by its **lowest** score across the four cases. Keep the four hard acceptance checks separate.

The second search ran 12 generations per family, again with 192 proposals per method per generation. Each family narrowed the original grid and varied an additional rule. The adaptive method retained 32 distinct combinations of ending balances and trade counts at the smaller account size under both cost levels. It sampled two different parents, crossed their values and redrew one to three coordinates. Two generations without a 0.001 improvement raised the fresh-draw fraction from 20% to 50%.

| Additional rule | Settings | Adaptive qualifiers | Uniform qualifiers | Passed every transfer test |
|---|---|---:|---:|---:|
| Minimum relative volume | 0.4 to 1.2 by 0.2 | 7 | 0 | 3 |
| Minimum intraday position weight | 4% to 20% by four points | 10 | 0 | 5 |
| Maximum position weight | 55%, 65%, 70%, 75%, 80%, 85% | 9 | 1 | 2 |
| Daily volatility floor | 0.5% to 0.9% by 0.1 point | 0 | 0 | 0 |
| Exit time, Eastern | 15:30, 15:40 or 15:45 | 5 | 0 | 0 |
| Combined filters | Three values each for minimum weight, maximum weight, volume and volatility floor | 5 | 0 | 1 |
| **Total** | **27,648 evaluations** | **36** | **1** | **11** |

The transfer tests added one minute of signal delay, tried intermediate balances of $250,000 and $500,000, broadened the portfolio’s dip-buying universe, and stressed market impact together with exit and rebalance delays. A candidate had to pass every group under the same settings. For example, among ten minimum-weight qualifiers, nine passed the delay test, nine passed the balance test, five passed the broader universe and ten passed the impact test. Only five specific candidates survived all four.

## Why eleven survivors were insufficient

Before examining the later year, each family nominated the best adaptive proposal, best uniform proposal and highest-ranked qualifying setting when distinct. This gave 17 frozen choices. They were selected differently from the eleven that passed every transfer check.

Two of the 17 passed all four comparisons under both delays when 2020–2024 was pooled. On 2024 alone at $100,000, normal costs and one-minute delay, the volume filter returned 24.59% annualized and the minimum-size filter returned 22.97%, compared with 26.17% for the unchanged account. The earlier search had already examined 2024. Its separate use here shows how a pooled result can conceal a reversal, with no claim of a fresh holdout.

A final test compared each frozen choice with the best apparent improvement available by chance across **92,160 trials**. That count included 64,512 settings from the first seven isolated searches and all 27,648 later proposals. The eighth isolated search added 9,216 settings to the portfolio replay but was absent from this statistical comparison. Replaying the same setting under additional conditions does not create another independent discovery.

For each trial, calculate 1,006 daily log-return differences against the normal-cost $100,000 account through 2023. Subtract each series’ own mean. Resample the same circular blocks of consecutive sessions across every trial, truncating the last block to restore the original length. For each draw, record the largest resampled mean divided by its block-based standard error across eligible trials. Repeat 3,999 times for each of two block lengths, 20 and 40 sessions.

Subtract the 95th percentile of those maxima times each finalist’s standard error from its observed mean. All 34 simultaneous lower bounds were negative. The smallest adjusted one-sided p-value was 0.867. This test conditions on the proposals that were actually generated. It cannot recreate the optimizer’s response to different market histories or include unrecorded searches.

The genetic search located qualifying settings more often per evaluation in both experiments. The evidence supported keeping the original portfolio. A future comparison can preserve that distinction by recording the evaluation budget, the full candidate population, the acceptance rules and the later diagnostic period before reviewing any winners.
