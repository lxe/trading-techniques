# Replacing fund exposure with futures contracts

**Lead L187**

Two vehicles representing the same market can produce different execution, financing and accounting costs.

## Proposed rule

Keep the original exposure targets while mapping QQQ to MNQ, SPY to MES, GLD to MGC and long or intermediate Treasuries to ZB or ZN. Separate intraday contracts closed daily from positions requiring rolls. Test crypto futures separately.

## Comparison

Compare with the original fund implementation, isolating modeled accounting treatment from tracking differences, actual roll costs and contract rounding. For an intraday Nasdaq breakout, first keep QQQ prices, volume and decision times and execute the same orders in Micro E-mini Nasdaq-100 futures (MNQ), rounding to whole contracts and valid ticks. Then compute the signal from futures prices and volume as a separate comparison. Changing both at once confounds the choice of instrument with the definition of a breakout.

## Recorded result

In an illustrative tax model holding pretax growth fixed, the mixed fund and futures implementation raised estimated annualized growth after modeled taxes from 14.66% to 16.79% at unlevered scale. The estimate isolates accounting assumptions and does not establish actual futures execution costs.

## Research value

2 + 2 + 1 + 1 — The vehicle mapping isolates a modeled accounting benefit, with roll costs and execution still unresolved.

## Related techniques

- [Testing whether a futures substitution is executable](../techniques/tax/contract-feasibility.md)
- [Charging both sides of a futures roll and removing displaced borrow](../techniques/tax/futures-carry-bridge.md)
- [Keeping futures signals on identifiable contracts](../techniques/data/contract-identity.md)
- [Testing that later prices cannot change submitted orders](../techniques/simulation/fill-perturbation.md)

## Related leads

- [Whole-contract feasibility during overlapping strategies](whole-contract-feasibility-during-overlapping-strategies.md)

## Sources

- [CME Group FAQ on Micro E-mini equity index futures](https://www.cmegroup.com/articles/faqs/frequently-asked-questions-micro-e-mini-equity-index-futures.html)
