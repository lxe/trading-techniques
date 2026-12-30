# Tax simulation and audit fixtures

A tax simulation replays executions into lots, recognizes gains and distributions under a dated policy, and records when tax payments remove investable cash. Keep a pretax execution ledger alongside it. The difference between them should be explainable by named accounting events.

These examples describe research software. An instrument’s eligibility, a broker’s lot instructions and a taxpayer’s circumstances can change the treatment. Store a policy version and its effective dates with the run. The US examples below use the referenced editions of the rules.

## A small accounting test

Buy ten shares at $100 and sell them for $90. Under a model that defers a stock loss on qualifying replacement purchases, buying four replacements at $92 within the matching window transfers $40 of the loss. The four adjusted shares have $102 basis each. The other $60 remains recognized if no other match occurs. A subsequent sale of the four at $104 produces $8. With no fees, the two recognized amounts sum to −$52, exactly the combined cash result.

Run the same test with the replacement order split into two fills, with a sale just before year-end and with a purchase after the matching window. Check quantity, basis and recognition year at each step. For the US treatment and its exceptions, see [IRS Publication 550](https://www.irs.gov/publications/p550) and the [replacement share matching rules](https://www.law.cornell.edu/cfr/text/26/1.1091-1).

## Twelve accounting failures and their regression tests

| Failure | Repair | Smallest useful check |
|---|---|---|
| Tax follows annual equity appreciation | [Classify recognized income](../techniques/tax/realized-tax-base.md) | An unsold appreciating ordinary position with no income produces no sale event. |
| A substitute appears before it exists | [Use dated contract eligibility](../techniques/tax/causal-contract-routing.md) | Truncating the funding history must leave earlier routes unchanged. Reject a backfilled warmup estimate. |
| Instrument totals drift from the ledger | [Reconcile by instrument and year](../techniques/tax/tax-ledger-reconciliation.md) | Account for each residual deferred amount and every rounding adjustment. |
| A contract gain is counted twice | [Reset basis after the annual mark](../techniques/tax/year-end-basis-reset.md) | Compare the sum of two years with the lifetime result of the same contract. |
| A loss disappears on a short cover | [Match replacement shorts separately](../techniques/tax/short-wash-matching.md) | Moving the deferred amount must reduce replacement proceeds. |
| Two sales reuse one acquisition | [Track remaining replacement capacity](../techniques/tax/replacement-capacity.md) | A fully matched share cannot absorb another loss. |
| An adjustment spreads over unrelated shares | [Split partially matched lots](../techniques/tax/partial-basis-split.md) | Dispose of the adjusted slice alone and check the untouched remainder. |
| Highest-cost disposal ordering leaks into replacement matching | [Preserve acquisition priority](../techniques/tax/acquisition-priority.md) | Swap acquisition prices while retaining dates and inspect the selected replacement. |
| A replacement restarts or extends holding time incorrectly | [Keep inherited time separate](../techniques/tax/inherited-holding-period.md) | A gap between positions contributes no days held. |
| Two products tracking the same asset inherit the same classification | [Route by instrument and wrapper](../techniques/tax/wrapper-tax-policy.md) | Vary the actual instrument while retaining the signal. |
| A distribution exemption applies to price gains | [Use qualifying distributions](../techniques/tax/qualifying-distributions.md) | Set distributions to zero while leaving appreciation positive. |
| A date or sign shortcut changes the result | [Test calendar anniversaries](../techniques/tax/calendar-anniversary.md) and [bridge futures carrying costs](../techniques/tax/futures-carry-bridge.md) | Cross a leap day, then check equal long and short roll notionals and displaced borrow. |

Check the applicable [capital gain holding period](https://www.irs.gov/taxtopics/tc409), [eligible contract definitions](https://www.law.cornell.edu/uscode/text/26/1256) and [state distribution rules](https://www.ftb.ca.gov/forms/2025/2025-1001-publication.pdf) independently. A passing fixture establishes the implemented calculation for those inputs. It cannot establish an unknown instrument’s classification.

## Comparing after-tax strategies

First replay identical orders under [different tax lot policies](../techniques/tax/lot-replay.md). If an experiment shifts exposure across accounts, [match combined risk](../techniques/tax/matched-location.md) and examine replacement trades across accounts, including the specific retirement-account case in [Revenue Ruling 2008-5](https://www.irs.gov/pub/irs-drop/rr-08-05.pdf).

Then allow the policy to change orders. Compare [loss harvesting frequency](../techniques/tax/harvest-frequency.md), [year-end deferral](../techniques/tax/year-boundary-deferral.md) and [eligibility near a holding threshold](../techniques/tax/gain-age-screen.md). Record skipped trades, additional turnover and gains that remain embedded in open positions.

Finally include [contract feasibility](../techniques/tax/contract-feasibility.md), [financing utilization](../techniques/tax/financing-utilization.md) and [reserve withdrawals](../techniques/tax/reserve-turnover.md). Report both ongoing wealth and [wealth after a common liquidation](../techniques/tax/liquidation-comparator.md). A strategy can appear to save tax simply by moving the payment beyond the end of the chart.
