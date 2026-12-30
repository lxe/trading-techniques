# Recognizing annual contract marks and resetting basis

For a scenario that marks designated contracts to market at year-end, insert a valuation event after the final eligible trade of each completed year. The event recognizes the change since entry or the previous mark and sets the reference price for the next period. It leaves the contract quantity unchanged.

Store the side separately from a positive contract count. In the model’s accounting currency, compute `side × contracts × multiplier × (mark − prior_basis)`, using +1 for a long and −1 for a short. Save the recognition and updated basis atomically under a unique lot and year key. Avoid posting the same amount to cash if the economic ledger already reflects daily settlement.

## Paired long and short fixture

Take one unit of each instrument, both with multiplier one.

| Side | Entry | Annual mark | Exit | First year | Next year |
|---|---:|---:|---:|---:|---:|
| Long | 100 | 112 | 120 | +12 | +8 |
| Short | 200 | 185 | 190 | +15 | −5 |

The two years recognize 27 and 3. The lifetime total of 30 equals the two entry-to-exit results. Reusing the original bases at exit would recognize the first year twice.

Run the schedule even during years without trades. Check contracts still held when replay ends, and label a partial final year separately. Reject a missing or stale required mark, including a prior price retained after a data outage. Reprocess the year boundary after a restart and require the same two journal entries and no additional cash movement.

## Research value

1 + 2 + 1 + 1 — Forgetting the annual basis reset recognizes the same price move again when an open contract closes.

## Method reference

- [IRS Publication 550 on investment income, wash sales and contract marks](https://www.irs.gov/publications/p550)


- [US Code section 1256 on year-end valuation of eligible contracts](https://www.law.cornell.edu/uscode/text/26/1256)

## Project evidence

- [Two contract marks across a year boundary](../../cases/study-year-end-basis-reset.md)

## Related techniques

- [Computing simulated tax from recognized gains](../tax/realized-tax-base.md)
- [Keeping futures signals on identifiable contracts](../data/contract-identity.md)
