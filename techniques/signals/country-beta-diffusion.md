# Testing whether a US equity move predicts country fund returns

Estimate each country fund’s rolling sensitivity to a US equity benchmark over a year of daily returns. At a scheduled monthly rebalance, calculate the benchmark’s preceding twenty-one-session return less the cash return over the same interval. Multiply each country beta by the sign of that excess return. A cross-sectional portfolio buys the three highest scores and sells the three lowest. A separate timing test holds the entire international basket after a positive US month and reserves cash otherwise.

## Example using funds on the same exchange

Calculate simple daily total returns in a common currency through month-end. Fit each beta as the covariance with the benchmark divided by benchmark variance using 252 paired returns. Skip an undefined estimate. For the direction, compare compounded returns on the benchmark and a cash instrument over the latest 21 sessions, including the completed month-end day. Hold cash for a tie. Require at least six funds so winners and losers cannot overlap. Break score ties by permanent identifier.

For illustration allocate +1/6 per winner and −1/6 per loser at the next tradable opening prices, then hold until the next rebalance. Pay both entry and exit spreads and stock loan costs. The separate positive-month timing strategy weights all eligible country funds equally and never goes short.

## Market exposure hidden by the dollar balance

Suppose the benchmark gains 1.3% while cash earns 0.4%. The positive sign favors funds with betas of 1.4, 1.2 and 1.1 over funds with betas of 0.7, 0.6 and 0.5. With equal weights and half the portfolio on each side, estimated net US beta is about +0.317. A negative benchmark month reverses both the ordering and the beta. Averaging those exposures over several cycles could disguise the strategy’s conditional market bet.

Dollar neutrality leaves market sensitivity whenever the selected groups differ in beta. US-listed country funds also trade after many underlying exchanges close. Their US closing prices can already incorporate information that is missing from the local index close. A test of local-market diffusion and a tradable US fund strategy may therefore have different outcomes.

A matched control takes the estimated net beta in the benchmark itself at the same opening auction and reserves the balance. In the example its signed weight is +0.317. Compare the resulting daily return difference, including financing. Also compare own-country momentum, a static international basket and a shifted US signal. Report each side in positive and negative US months.

## Research value

2 + 2 + 1 + 1 — Trading calendars can turn an apparent country lead into a stale close.

## Method reference

- [International Stock Return Predictability: What Is the Role of the United States?](https://ideas.repec.org/a/bla/jfinan/v68y2013i4p1633-1662.html)

## Project evidence

- [Testing whether a US equity move predicts country fund returns](../../cases/study-country-beta-diffusion.md)

## Related techniques

- [Separating a signal from passive exposure](../design/matched-controls.md)
- [Removing assets and shifting rebalance days](../validation/universe-ablations.md)
