# Screening contract size against instruments actually traded

A list of permitted futures substitutions can include markets that a strategy never enters. A screen that takes the largest contract in that list can disqualify a portfolio because of an instrument absent from the simulated orders.

## Separate eligibility from usage

Create a dated mapping of eligible instruments to their contract or contract bundle. For a historical substitution scenario, intersect the eligible names with the symbols having nonzero fills. If routing depends on the entry date or market conditions, narrow that set again to entries that actually qualify. Preserve intraday round trips even when their overnight weight is zero.

Deduplicate identical contract requirements before listing their sizes. For each active route, divide the notional of the minimum tradable unit by starting portfolio value. For an indivisible pair use the required units of both legs. Report the largest step, the stated size limit and a separate minimum-capital check. Missing contract specifications should stop the calculation.

## A contract that changes the result

Suppose an illustrative portfolio of 80,000 permits contracts worth 12,000 and 24,000. A 25% step limit admits the first at 15% and excludes the second at 30%. With fills only in the first underlying, the historical exposure passes. Add a single intraday round trip in the second and require the screen to fail.

Keep a separate prospective screen covering every permitted future entry. Passing on the historical subset cannot guarantee that later signals will fit. Even an active contract below the threshold can be too large for a small target or exceed available collateral.

## Research value

2 + 2 + 1 + 1 — The instruments that determine historical contract size can differ from both the permitted universe and the overnight holdings.

## Project evidence

- [An unused contract in the portfolio feasibility report](../../cases/study-active-contract-screen.md)

## Related techniques

- [Testing whether a futures substitution is executable](../tax/contract-feasibility.md)
- [Choosing a contract at entry with lagged funding data](../tax/causal-contract-routing.md)
- [Replaying the strategy when capital changes the available trades](../tax/capital-specific-capture.md)
