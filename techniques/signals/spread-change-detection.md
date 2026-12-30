# Pausing pairs trades after a change in spread behavior

A pair trade relies on two prices returning to a familiar relationship. Large, repeated forecast errors can signal that this relationship has changed. A cumulative detector reduces exposure by blocking new trades during those episodes. The research question is whether the losses avoided exceed the profitable reversals missed while paused.

## A fixed calibration block

For illustration, fit the following on 252 aligned daily closing observations of two instruments A and B with positive prices. Regress log A on an intercept and log B to estimate hedge ratio β. Construct x = log A − β log B and fit x[t] = a + b × x[t−1] + error[t] by ordinary least squares. Freeze these coefficients, the residual standard deviation s and the mean and standard deviation of x for a subsequent sixty-session monitoring block. Require positive dispersions and a positive hedge ratio. Use natural logs throughout.

## A daily monitoring rule

    surprise = (x[t] − a − b × x[t−1]) / s
    C = max(0, C + surprise² − 1.5)
    if C >= 8: paused = true
    if C < 2: paused = false

Initialize C at zero and update after every close, even while paused. In this example require |b| below 0.95 for new entries. When unpaused, buy the spread two standard deviations below its calibration mean or sell it two deviations above. A long spread buys one unit of A notional and sells β units of B notional. Reverse both signs for a short. Execute at the next open. Exit on crossing the mean, after ten held sessions or at the monitoring block’s end. This example allows existing positions to continue during a pause.

## A detector check

Surprises of 2, 2 and 2.5 give C values of 2.5, 5 and 9.75. The third observation suppresses a new trade before the order is submitted. With subsequent zero surprises, five quiet observations leave C at 2.25 and a sixth brings it to 0.75, rearming the strategy.

If the current observation influences both hedge estimation and the residual scale, a structural break can be partly absorbed before the detector sees it. Recomputing historical spread values with a changing coefficient also changes the interpretation of the error sequence. A high price correlation alone does not establish that the spread reverts.

Compare plain pairs trading with persistence-only and combined filters. Record vetoed entries, forced exits and the return during each pause. Stress the detector with a synthetic permanent level shift and a one-bar error. Charge borrow on the actual short leg and include hedge adjustments in turnover.

## Research value

1 + 1 + 0 + 1 — A change statistic needs a causal reference window and a rule for a flat baseline.

## Method reference

- [Pairs Trading: A Change Point Perspective](https://arxiv.org/abs/2612.35567)

## Project evidence

- [Pausing pairs trades after a change in spread behavior](../../cases/study-spread-change-detection.md)

## Related techniques

- [Testing a neighborhood around a cutoff](../validation/threshold-neighborhood.md)
- [Separating spread, slippage and borrow](../execution/cost-ladder.md)
