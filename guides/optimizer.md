# Genetic search, uniform sampling and the cost of screening out candidates

A genetic algorithm and a uniform sampler each tested 36,864 settings for an intraday breakout strategy. The highest score came from the genetic algorithm in **all eight paired searches**. It found 123 positive scores against two for uniform sampling. The score measured the trades in isolation, so a second simulator replayed all 73,728 proposals alongside the other positions that competed for the same capital.

That complete replay revealed the cost of a plausible shortcut. Requiring a positive score before replay would have discarded **1,697 of 1,808 settings that improved growth across four account configurations**. All 1,808 also increased volatility in at least one configuration. Under a rule requiring both faster growth and no additional risk, neither method produced a replacement.

A second experiment used the whole account to rank candidates during the search. Eleven settings survived additional tests. Evaluating that evidence required accounting for the thousands of alternatives considered along the way.

## What one evaluation simulated

The first search used 2020–2024 data for two exchange-traded funds, SPY and QQQ. At half-hour checkpoints beginning at 10:00 Eastern, the strategy compared each price with a band around the opening price and previous close. The band width came from the average absolute move since the open at the same checkpoint on earlier sessions. The simulator averaged available estimates over 10, 14 and 20 prior observations. A long breakout had to clear both the upper band and the session’s volume-weighted average price. A short required a price below both the lower band and the volume-weighted average.

For example, suppose a fund opens at $100 after closing at $101. If the estimated absolute move is 0.5%, the upper band is $101 × 1.005 = $101.505 and the lower band is $100 × 0.995 = $99.50. With a volume-weighted average of $101.60, a price of $101.55 clears the upper band but fails the second condition. At $101.65 the long signal passes both. A later execution price can still erase the advantage.

The [fast evaluator](../techniques/optimization/overlay-screen.md) prepared price, band, volume-weighted price and delayed execution observations once for each clock offset. Each trial then applied a small set of rules to those observations. The table gives the unchanged strategy and the alternatives tested for each parameter.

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

The first-hour high minus low became observable at 10:30. Divide it by the average true range over the previous 14 sessions. Reject an entry when this ratio exceeds its ceiling and the shifted checkpoint is strictly after the chosen cutoff. For a 10:35 cutoff, a decision at 10:35 is still exempt. The schedule switch blocks entries at the unshifted checkpoints from 12:00 through 13:00 and at 15:30. An additional limit allows at most two entries per fund per session across both directions.

For an open long, measure the price gap above the higher of the upper band and the volume-weighted average. Reverse the comparison for a short, measuring the gap below the lower of its two boundaries. Keep the position until its gap falls below minus the buffer times the opening price times the estimated absolute move, unless a valid opposite entry reverses it sooner. Liquidate remaining positions ten minutes before the exchange close.

Moving a checkpoint changed which observations generated the signal. Delaying a fill changed the execution observation after that decision.

The screen used a fixed $100,000 reference amount. For each fund, estimate volatility as the sample standard deviation of the prior 14 daily log returns, with a 0.4% floor. Divide 1.6% times the fund’s risk share by this estimate and cap the position at 90% of reference capital. Multiply the resulting fraction by $100,000 and convert that dollar target to whole shares at the delayed execution price. This convention allows a dollar target to translate into different quantities at execution. It cannot establish that a share quantity chosen earlier would have been affordable. Orders incurred a half-cent spread allowance per share, additional slippage and a commission of half a cent per share with a $1 minimum and a 1% traded-value cap.

## Keeping the search budgets equal

The eight [parameter lists](../techniques/optimization/grid-encoding.md) contained 599,040 possible combinations. Encode a proposal by the eight integer positions in those lists. Reserve the original combination before drawing proposals. Keep a shared set of evaluated tuples across both methods and import earlier draws on each restart. A repeated tuple gets redrawn without consuming another evaluation. Different settings can still produce identical trading histories. Across eight searches, 73,728 distinct tuples produced 73,651 distinguishable pairs of normal and stressed daily return paths after rounding returns to ten decimal places.

Each search ran 24 generations of 192 adaptive and 192 uniform proposals. In each generation the adaptive arm reserved its draws first. The first generation sampled both groups uniformly. After that the uniform group continued to draw unused tuples. The adaptive group used the following procedure.

1. Rank earlier adaptive proposals by score and keep up to 64 [distinct return paths](../techniques/optimization/path-deduplication.md). Some restarts also limited the pool to four representatives per group of similar timing and buffer settings.
2. In each [parent tournament](../techniques/optimization/tournament-breeding.md), draw three pool ranks with replacement and take the best. Repeat independently for a second parent. For each parameter, flip a fair coin to choose its parent.
3. Mutate each inherited parameter with 18% probability. A mutation drew a new legal value 45% of the time. Otherwise it moved one index up or down with wraparound. A redraw could leave the value unchanged, while moving down from the first value could jump to the last.
4. Replace breeding with a fresh uniform proposal 20% of the time. Every six generations, [widen exploration](../techniques/optimization/adaptive-exploration.md) if fewer than 70% of adaptive proposals produced new paths, the best score improved by less than 0.001, or uniform sampling led. The wider setting used 50% fresh draws and 35% mutation per coordinate.

Uniform candidates never supplied parents. They did influence how aggressively the adaptive search explored. The eight runs also drew from a progressively depleted grid. The first run alone supplied 97 of the 123 positive adaptive scores, and the final four runs supplied none.

## The isolated strategy score

Each [fitness evaluation](../techniques/optimization/stress-fitness.md) ran the trial twice. Normal execution used one minute of delay and one basis point of additional slippage. Stress used two minutes and two basis points. A basis point equals 0.01%. Compare each trial with the unchanged strategy under the same conditions.

Let G and S be the changes in mean daily log return times 252 under normal and stressed execution. For each year, average the two daily log-return differences, take the mean for the year and multiply by 252. Let Q be the lower quartile of these annual values.

Under normal execution, measure increases in annualized volatility V, peak-to-trough loss D, mean daily loss in the worst 5% of sessions T, and annual one-way turnover U. Express returns and risks as decimal fractions. Only positive increases incur penalties. Use the sample standard deviation of simple daily returns times the square root of 252 for volatility. Take the worst 5% of days, rounding the count up if fractional. Turnover counts the absolute value of all purchases and sales divided by the reference capital, annualized by multiplying average daily turnover by 252.

```text
score = 0.35 G + 0.35 S + 0.30 Q
        − max(V, 0) − 0.5 max(D, 0)
        − 10 max(T, 0) − 0.00005 max(U, 0)
```

The first run’s leader appeared in generation five. Its normal and stressed growth increments were 0.01261 and 0.01344. The tail-loss penalty consumed 0.00256, leaving a score of 0.00676 after the other terms. A separate measure averaged the differences in simple daily return across the two execution models. This arithmetic advantage averaged 0.517 basis points per day. Removing the five best days reduced that advantage to 0.046. Across 497 later observations on previously inspected history the advantage averaged −0.110 basis points per day. The archived trial summary retained the score but omitted Q, so the summary alone cannot independently reconstruct every score term.

## Comparing the best scores at equal budgets

Each line pairs two methods after [4,608 evaluations apiece](../techniques/optimization/equal-budget-search.md). The maxima refer to the entire search through generation 24. A positive score means the weighted gains exceeded the penalties. It does not guarantee that the strategy made money.

| Search | Genetic maximum | Uniform maximum | Genetic positives | Uniform positives |
|---|---:|---:|---:|---:|
| 1 | 0.006761 | 0.002639 | 97 | 1 |
| 2 | 0.004417 | −0.003364 | 23 | 0 |
| 3 | 0.002073 | 0.000029 | 2 | 1 |
| 4 | 0.000075 | −0.002711 | 1 | 0 |
| 5 | −0.000886 | −0.005673 | 0 | 0 |
| 6 | −0.001295 | −0.006442 | 0 | 0 |
| 7 | −0.000953 | −0.007046 | 0 | 0 |
| 8 | −0.002463 | −0.008080 | 0 | 0 |

In search one, the genetic arm first cleared zero in generation three and hit its maximum in generation five. The first uniform success arrived in generation eleven. In search eight the best genetic result still lost to the unchanged strategy on this score. The eight head-to-head wins describe the realized searches. The shared grid, changing parent policy and common price history make an independent coin-flip test inappropriate.

## Replaying the whole account

The next test placed every setting in the portfolio with its other holdings, cash constraints, integer shares and competing orders. Each had to beat an unchanged portfolio at $100,000 and $1 million under both normal and doubled costs. In each of those four comparisons, growth had to increase while volatility, drawdown magnitude and average loss on the worst 5% of days could stay level or decline.

Call a setting a **growth winner** when its annualized mean log return exceeds that of the unchanged account in all four comparisons. Call it a **joint pass** only when it also meets all twelve risk comparisons. The weighted score can reward a growth gain that compensates for a risk penalty. The joint rule rejects that exchange.

| Proposals | Positive score | Growth winners | Both | Growth winners missed by a positive cutoff | Joint passes |
|---|---:|---:|---:|---:|---:|
| Genetic | 123 | 1,700 | 110 | 1,590 | 0 |
| Uniform | 2 | 108 | 1 | 107 | 0 |
| Total | 125 | 1,808 | 111 | 1,697 | 0 |

The totals alone give a useful lower bound. Even if every positive score belonged to a growth winner, a strict positive cutoff could retain at most 125. At least 1,808 − 125 = 1,683 growth winners would be lost, or 93.09%. Applying the same argument within each search gives the same bound. Splitting further by method and generation raises it to 1,684. In generation ten of the third search, the uniform arm had one positive score and no growth winner.

Matching each proposal to its replay gives the exact count. The screen had **88.80% precision** for growth, because 111 of the 125 positives improved growth in every configuration. Its **recall was 6.14%**, because those same 111 represented only a small fraction of 1,808 growth winners. It would have discarded 93.86% of them. Even the final four searches, which had no positive scores at all, contained 429 growth winners.

The interpretation changes with the decision. If the aim is to explore growth at different risk levels, replay a sample of proposals below the cutoff before trusting it to prune expensive work. If the aim is to replace the strategy under the joint rule, there were zero qualifying settings. [Recall for the joint rule](../techniques/optimization/screen-recall.md) is therefore undefined. These results describe filtering the proposals after generation. Using the cutoff to select parents would change the search itself.

## Changing the objective and the search

A second search used the [whole account for selection](../techniques/optimization/worst-case-ranking.md) on 2020–2023. For each of the four cases, start with the annualized log-growth difference. Subtract the same volatility, drawdown and tail penalties as above. Replace the turnover penalty with one fifth of the magnitude of the worst negative calendar-year log-growth difference. Rank each candidate by its **lowest** score across the four cases. Keep the four hard acceptance checks separate.

The second search ran 12 generations per family, again with 192 proposals per method per generation. Each family revised the parameter lists and varied an additional rule. For example, the exit-time family limited checkpoint offsets to zero or one minute. The adaptive method retained 32 distinct combinations of ending balances and trade counts at the smaller account size under both cost levels. It sampled two different parents, crossed their values and redrew one to three coordinates. Two generations without a 0.001 improvement raised the fresh-draw fraction from 20% to 50%.

| Additional rule | Settings | Adaptive qualifiers | Uniform qualifiers | Passed every transfer test |
|---|---|---:|---:|---:|
| Minimum relative volume | 0.4 to 1.2 by 0.2 | 7 | 0 | 3 |
| Minimum intraday position weight | 4% to 20% by four points | 10 | 0 | 5 |
| Maximum position weight | 55%, 65%, 70%, 75%, 80%, 85% | 9 | 1 | 2 |
| Daily volatility floor | 0.5% to 0.9% by 0.1 point | 0 | 0 | 0 |
| Exit time, Eastern | 15:30, 15:40 or 15:45 | 5 | 0 | 0 |
| Combined filters | Three values each for minimum weight, maximum weight, volume and volatility floor | 5 | 0 | 1 |
| **Total** | **27,648 evaluations** | **36** | **1** | **11** |

The [transfer tests](../techniques/optimization/transfer-intersection.md) added one minute of signal delay, tried intermediate balances of $250,000 and $500,000, broadened the portfolio’s dip-buying universe, and stressed market impact together with exit and rebalance delays. A candidate had to pass every group under the same settings. For example, among ten minimum-weight qualifiers, nine passed the delay test, nine passed the balance test, five passed the broader universe and ten passed the impact test. Only five specific candidates survived all four.

## Why eleven survivors were insufficient

Before examining the later year in this experiment, each family nominated the best adaptive proposal, best uniform proposal and highest-ranked qualifying setting when distinct. This gave 17 frozen choices. They were selected differently from the eleven that passed every transfer check.

Two of the 17 passed all four comparisons under both delays when 2020–2024 was pooled. On 2024 alone at $100,000, normal costs and one-minute delay, the volume filter returned 24.59% annualized and the minimum-size filter returned 22.97%, compared with 26.17% for the unchanged account. The earlier search had already examined 2024. Its separate use here shows how a pooled result can conceal a reversal, with no claim of a fresh holdout.

A [selection-adjusted test](../techniques/optimization/selection-maxima.md) compared each frozen choice with the best apparent improvement available by chance across **92,160 trials**. That count included 64,512 settings from the first seven isolated searches and all 27,648 later proposals. The eighth isolated search added 9,216 settings to the portfolio replay but was absent from this statistical comparison. Replaying the same setting under additional conditions does not create another independent discovery.

For each trial, calculate 1,006 daily log-return differences against the normal-cost $100,000 account through 2023. Subtract each series’ own mean. Resample the [same circular blocks](../techniques/optimization/block-multiplicities.md) of consecutive sessions across every trial, truncating the last block to restore the original length. For each trial divide its resampled mean by its block-based standard error, excluding standard errors at or below 10⁻¹⁴ in daily return units. Record the largest ratio across trials. Repeat 3,999 times for each of two block lengths, 20 and 40 sessions.

Subtract the 95th percentile of those maxima times each finalist’s standard error from its observed mean. All 34 simultaneous lower bounds were negative. The least negative bound was −0.8051 basis points per day. In that 40-session calculation, a mean gain of 0.9071 fell short of the required margin of 3.7835 × 0.4526 basis points per day. The smallest adjusted one-sided p-value was 0.867. This test conditions on the proposals that were actually generated. It cannot recreate the optimizer’s response to different market histories or include unrecorded searches.

The evidence supported keeping the original portfolio. For a follow-up search, record the evaluation budget, acceptance rules and later diagnostic period before reviewing any winners. Save rejected proposals along with accepted ones so the next review can measure what an early cutoff would have cost.

## Reproducing the comparison

Run this command from the repository root with Python 3. It uses only the standard library.

```sh
python3 examples/optimizer/check.py
```

The example files contain anonymous outcomes. The two first-search files were prepared by matching each archived proposal to its account replay within the same search, checking its position, method, generation and all eight parameter values. The score sign had to agree, and the four sets of growth and risk differences were checked against their corresponding controls.

- `examples/optimizer/screen.csv` gives each batch's maximum and one positive-score flag per proposal. The maximum is for that generation alone. Take the running maximum within each search and method to draw the learning curve.
- `examples/optimizer/account.csv` gives growth, increased volatility and joint-pass flags. Match rows on search, method and generation. Within each field, the 192 characters preserve proposal order. An `X` means true and a period means false. Count positions marked in both the positive and growth strings to recover the overlap. Count positions marked only in growth to recover the misses.
- `examples/optimizer/transfer.csv` gives counts for each family and method. Its flags cover only the initial qualifiers, in the same order across the four transfer tests. Count positions marked in all four strings. An empty string means no initial qualifiers.
- `examples/optimizer/selection.csv` gives one row per frozen choice. The pooled count covers four account comparisons at two delays. The later growth columns are annualized decimal returns for the smaller account at normal costs and one-minute delay. The two sets of standard errors, critical values, lower bounds and adjusted p-values correspond to the 20- and 40-session block lengths. Means, errors and bounds are in basis points per day.

The checker reconstructs the counts, paired maxima, screening bounds, exact overlap, transfer intersections and simultaneous lower bounds. It relies on the recorded classifications, the alignment of positions within each batch and the supplied statistical estimates. Regenerating trade paths, checking the original parameter match or resampling the selection statistics requires data beyond these files.
