# Auction demand using dealer awards and bid coverage

The auction demand hypothesis predicts that heavy dealer purchases of newly issued debt will weigh on bond prices. A large volume of bids relative to the offering points the other way. Test whether information in the published awards adds anything to a strategy that simply buys bonds after every auction.

## Measuring demand by maturity

Keep separate histories for each maturity of nominal debt. Use one final award record per auction, preserving when each revision became available. Bid coverage is the amount bid divided by the amount offered, using a consistent published definition. Dealer share is the amount awarded to primary dealers divided by total awards.

For each measure, subtract its mean over the preceding twelve auctions of that maturity and divide by their sample standard deviation. Skip the observation if either series lacks twelve values or has zero dispersion. Compute the score as half the standardized coverage minus half the standardized dealer share.

## Example execution rules

Choose one liquid bond fund per maturity in advance. For illustration, use an intermediate Treasury fund for ten-year issues and a long-duration fund for thirty-year issues. When the absolute score reaches 0.75, buy for a positive score and sell short for a negative one. Hold one fixed unit of exposure per event, entering on the first executable quote after the 15:55 New York decision and exiting at the close of the third subsequent trading session.

Suppose earlier auctions averaged 2.40 bids per unit offered with a standard deviation of 0.10. Dealer awards averaged 20% with a four-point deviation. Current coverage of 2.55 scores +1.5 and a dealer share of 16% scores −1. The composite is +1.25. If results arrive at 13:03 and the simulated decision is at 15:55, a three-session holding period starts earning returns after entry. The move immediately after the auction is already gone.

## Release and timing controls

An auction deadline identifies when bidding stops. The award details can become observable later. A daily archive with only the auction date leaves uncertainty about publication delays. Flat twelve-auction histories also make standardization undefined.

If the result has no verifiable same-day timestamp, omit that event from the intraday test. For delayed results use the first scheduled decision after publication. Save the first observed release time and rerun entry one session later. Compare with buying every auction, applying the same score twelve auctions late and reversing the sign on exactly the selected dates. Inspect the overlap with unrelated calendar trades in the same fund.

## Research value

1 + 2 + 0 + 1 — Using award data before publication creates a fictitious auction signal.

## Method reference

- [api.fiscaldata.treasury.gov · auctions query](https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/auctions_query)
- [TreasuryDirect auction data](https://www.treasurydirect.gov/TA_WS/securities/search?format=json)

## Project evidence

- [Auction demand using dealer awards and bid coverage](../../cases/study-auction-demand-surprise.md)

## Related techniques

- [Separating a signal from passive exposure](../design/matched-controls.md)
- [Defining event windows in exchange sessions](../signals/session-calendar.md)
