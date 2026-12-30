# Attributing modeled distribution relief to actual holdings

A scenario that assigns special treatment to part of a fund distribution needs evidence of an eligible payout. Average portfolio weight multiplied by an interest-rate assumption can create a benefit during a period with no payout at all.

Use an event table with instrument, entitlement date, cash per share or distribution yield, applicable fraction and source period. Under a prior-close entitlement convention, snapshot the eligible units before the ex-date. Multiply those units by cash per share and the applicable fraction. If using a yield, apply it to the matching prior value and verify the price denominator. A missing event feed is a coverage failure, distinct from a complete feed with zero payouts.

## Separating a payment from appreciation

Assume 200 fund shares priced at $50 before a 0.4% distribution. With an illustrative qualifying fraction of 75%, the $40 gross payment contains $30 assigned to the special category. Buying after entitlement creates no payment. Replacing the entire fund with a futures contract before entitlement also removes that fund distribution.

With raw prices, maintain income separately from sale gains. A total-return feed may already embed distributions. Reconcile its adjustment convention before reclassifying anything. A shortcut that removes up to the distribution amount from positive realized gains on the same fund needs a separate check against actual payment records. Selling at a loss exposes its limitations.

Test a year with positive capital gains and no distributions, a payment on a retained fund alongside two replaced funds, and an unrelated equity gain. Only the retained fund should contribute qualifying income. Pass the same per-instrument event amounts through the report generator and verify that it reproduces the ledger.

## Research value

2 + 2 + 1 + 1 — An annual weight proxy can manufacture qualifying income on gains or a fund that the scenario no longer holds.

## Method reference

- [California adjustments for qualifying fund distributions in 2025](https://www.ftb.ca.gov/forms/2025/2025-1001-publication.pdf)

## Project evidence

- [Excluding absent distributions and substituted fund holdings](../../cases/study-qualifying-distributions.md)

## Related techniques

- [Computing simulated tax from recognized gains](../tax/realized-tax-base.md)
- [Reconstructing ex-date distributions in a raw-price simulation](../data/raw-action-accounting.md)
