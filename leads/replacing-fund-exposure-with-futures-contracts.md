# Replacing fund exposure with futures contracts

**Lead L187**

Two vehicles representing the same market can produce different execution, financing and accounting costs.

## Proposed rule

Keep the original exposure targets while mapping QQQ to MNQ, SPY to MES, GLD to MGC and long or intermediate Treasuries to ZB or ZN. Separate intraday contracts closed daily from positions requiring rolls. Test crypto futures separately.

## Comparison

Compare with the original fund implementation, isolating modeled accounting treatment from tracking differences, actual roll costs and contract rounding.

## Recorded result

In an illustrative tax model holding pretax growth fixed, the mixed fund and futures implementation raised estimated annualized growth after modeled taxes from 14.66% to 16.79% at unlevered scale. The estimate isolates accounting assumptions and does not establish actual futures execution costs.

## Research value

2 + 2 + 1 + 1 — The vehicle mapping isolates a modeled accounting benefit, with roll costs and execution still unresolved.

## Related techniques

- [Testing whether a futures substitution is executable](../techniques/tax/contract-feasibility.md)
- [Charging both sides of a futures roll and removing displaced borrow](../techniques/tax/futures-carry-bridge.md)

## Related leads

- [Whole-contract feasibility during overlapping strategies](whole-contract-feasibility-during-overlapping-strategies.md)
