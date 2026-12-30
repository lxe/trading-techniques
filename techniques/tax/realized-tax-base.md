# Computing simulated tax from recognized gains

Keep separate annual records for economic returns and recognized income. The return changes account value. The income record explains which events enter a scenario’s tax calculation. A price change on an open investment can affect just the first record, while selling a winning lot as another position falls can increase recognized gains in a flat year.

For each year, group closed-lot gains by holding period. Keep annual contract marks, distributions, eligible expenses and unused loss balances in separate fields. Apply the scenario’s allocation rules and loss limits before calling its tax function. Subtract the tax on the same baseline without the portfolio to isolate the incremental charge.

```text
scale = opening_after_tax_value / opening_reference_value
recognized = reference_realizations × scale
economic_change = opening_after_tax_value × net_return
closing_after_tax_value = opening_after_tax_value + economic_change − incremental_tax
```

Scale only amounts denominated in the reference portfolio’s dollars. Carry prior simulated losses in their own dollar units. A nonpositive reference balance invalidates the ratio. This shortcut assumes positions scale proportionally. Fixed fees, whole contracts and cash constraints can require a fresh account replay.

## Two independent controls

In a synthetic model with a flat 25% rate, start with $10,000. A 10% rise with no recognized events produces $11,000 after tax. A flat year with a $1,000 realized gain offset economically by an unrealized loss produces $9,750. Adding the gain again to account value would double-count it.

Repeat the second case with the reference portfolio twice the simulated size and twice the dollar gains. Both ending values should agree. Check that the reported chart uses the same opening balances and recognized amounts as the annual ledger.

## Research value

0 + 2 + 0 + 1 — Taxing appreciation as realized income can invert a comparison between low-turnover and frequently traded portfolios.

## Method reference

- [IRS Topic 409 on capital gains, losses and holding periods](https://www.irs.gov/taxtopics/tc409)

## Project evidence

- [Separating economic return and realized income in a flat year](../../cases/study-realized-tax-base.md)

## Related techniques

- [Reconciling annual gains with instrument-level tax records](../tax/tax-ledger-reconciliation.md)
- [Replaying tax lot selection across accounting periods](../tax/lot-replay.md)
