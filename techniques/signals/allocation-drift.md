# Estimating rebalancing pressure from portfolio drift

A fixed-weight investor may need to sell the better-performing asset to restore target weights. The forecast is that other investors following the same mandate will create temporary buying or selling pressure. The simulator needs two separate accounts of what happens. One tracks the hypothetical investor’s holdings. The other trades in anticipation of the rebalance.

## Tracking the mandate

Start with an equity fraction w and a bond fraction 1 − w. Let e and b be each day's simple total returns in the same currency. At the end of every session update the fraction before testing for a rebalance.

    equity = w × (1 + e)
    bonds = (1 − w) × (1 + b)
    w = equity / (equity + bonds)
    drift = w − target

A positive drift implies an equity sale and bond purchase. The implied dollars sold equal drift times portfolio value. This model assumes no net subscriptions, withdrawals or intervening hedge trades.

## Two hypothetical policies

Start at 60% equity and 40% bonds. If equity gains 10% and bonds are flat, the equity fraction becomes 0.66 / 1.06 = 62.26%. A three-percentage-point drift trigger stays silent. A separate month-end model that scales a two-point deviation to full strength would already signal its maximum equity sale. Resetting both models every morning would prevent small daily moves from accumulating into a threshold crossing.

For a calendar test, calculate the drift at the penultimate session’s close, set the signed equity weight to −0.5 × clip(drift / 0.02, −1, 1) and take the opposite bond weight. Here clip limits the ratio to the indicated bounds. Enter at the next open and exit at month-end close. Continue the mandate through the close and then reset it, even if the forecast trade was never filled.

For a threshold test, wait for absolute drift of at least 0.03. Trade the same direction for one session starting at the next open and reset the mandate then. Never count a forecast order as evidence that an actual institution traded.

## Separating flow from ordinary reversal

Separate continuous triggers from calendar resets. Freeze a lagged threshold, entry clock and holding period. Compare against a rule fading the same relative return without the mandate reset. Measure exposure on the incumbent portfolio’s worst days and rerun with an alternative duration proxy. Record whether any benefit survives during the most recent period.

## Research value

2 + 1 + 1 + 1 — A simulated target allocation reveals when mechanical rebalancing might actually trigger.

## Method reference

- [The Unintended Consequences of Rebalancing](https://www.nber.org/papers/w33554)

## Project evidence

- [Estimating rebalancing pressure from portfolio drift](../../cases/study-allocation-drift.md)

## Related techniques

- [Defining event windows in exchange sessions](../signals/session-calendar.md)
- [Testing a new strategy in a shared account](../portfolio/marginal-contribution.md)
