# Separating a signal from passive exposure

Measure how much a scheduled event adds beyond ordinary exposure to the same asset. For each event, select a comparison session using a frozen matching rule. Match weekday, minutes held and a volatility bucket computed before entry. Sample from eligible non-event sessions without using the realized return. Fix the seed and specify whether a comparison date may be reused.

A proposed filter holds a bond fund on 23 afternoons that precede events. A cash comparison captures both event timing and the normal afternoon return of the bond fund. Build a second schedule that samples 23 non-event afternoons matched on weekday, duration and information available at entry. Apply identical position sizing, financing, spread and close rules.

If the event arm earns 12 basis points per trade and the matched schedule earns 11, the estimated timing increment is one basis point. Check how much the estimate changes under different frozen matching seeds. When eligible afternoons are scarce, report reuse and the number of distinct matched dates.

## What the difference measures

Subtract each matched net return from the corresponding event return at equal starting notional. Average the differences over eligible events and report the number unmatched. Also run the unconditional daily schedule. If the unconditional schedule performs well but event-minus-matched returns are flat, the apparent benefit may reflect the time spent holding the asset. Group overlapping events before estimating uncertainty.

## Research value

1 + 3 + 1 + 1 — A matched holding period can explain nearly all the apparent gain attributed to event timing.

## Project evidence

- [Options expiration drift](../../cases/calendar.md)
- [Cross-sectional perpetual futures momentum](../../cases/crypto.md)
- [Overnight shock continuation](../../cases/overnight.md)

## Related techniques

- [Paired block intervals for incremental performance](../validation/paired-bootstrap.md)
- [Testing direction with inverted and delayed signals](../design/inverted-controls.md)
- [Aligning a funding benchmark with the simulation calendar](../data/point-in-time-rate.md)
- [Separating replacement value from reducing incumbent exposure](../portfolio/scaled-incumbent.md)
- [Auction demand using dealer awards and bid coverage](../signals/auction-demand-surprise.md)
- [Distinguishing front-end easing from a rise in long yields](../signals/bull-steepening-trigger.md)
- [Testing whether a US equity move predicts country fund returns](../signals/country-beta-diffusion.md)
- [Reversal of credit losses after hedging rate exposure](../signals/credit-residual-reversal.md)
- [Removing a slow rate trend before trading bond duration](../signals/cyclical-yield-factor.md)
- [Defensive allocation by stock–bond correlation and yield changes](../portfolio/defensive-asset-routing.md)
- [Testing equity signals on duration-hedged credit positions](../signals/equity-credit-spillover.md)
- [Timing equity exposure with an implied-minus-realized variance proxy](../signals/implied-realized-variance.md)
- [Separating industry leadership from follower reversal](../signals/industry-leader-diffusion.md)
- [Momentum measured over the older half of the year](../signals/intermediate-momentum-window.md)
- [Using morning credit and rate moves to test afternoon equity direction](../signals/morning-credit-lead.md)
- [Ranking stocks by the frequency of overnight gains that reverse](../signals/overnight-reversal-frequency.md)
- [Testing Treasury returns after an auction clears](../signals/post-auction-relief.md)
- [Hedging pressure and changes in speculative positioning](../signals/trader-positioning-pressure.md)
- [Sorting markets by the variability of realized volatility](../signals/volatility-dispersion-rank.md)
- [Measuring optimizer performance against random search](../optimization/equal-budget-search.md)
- [Measuring the interaction between two portfolio changes](../optimization/factorial-interaction.md)
