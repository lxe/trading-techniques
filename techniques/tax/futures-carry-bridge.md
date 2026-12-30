# Charging both sides of a futures roll and removing displaced borrow

When a replay substitutes futures for a borrowed instrument, start with a ledger of which costs the reference return already includes. Restore only the borrow cost attributable to positions actually replaced. Charge the futures scenario for its own roll, financing and collateral assumptions before computing incremental tax.

For each session, record absolute overnight contract exposure divided by account value. Average across all modeled sessions, including zero exposure. Taking the absolute value after averaging can erase a position that alternates long and short. For an annualized approximation multiply mean absolute weight by annual roll cost in basis points and divide by 10,000. Use actual roll trades when available and avoid charging the approximation again.

## Synthetic cost reconciliation

Suppose four overnight exposures are +25%, +20%, −10% and +10%. Their absolute weights sum to 65%. A six-basis-point annual roll assumption costs 3.9 portfolio basis points. Summing signed weights first would charge 2.7. If replacing the short eliminates eight basis points of borrowing already deducted from the reference return, the modeled change before other costs is +4.1 basis points.

Keep a per-instrument record of saved and remaining borrow. Their sum should equal the original charge. Missing attribution calls for a sensitivity range. A partial substitution cannot justify automatically restoring all borrowing. Keep any separate assumption about deductibility outside the economic return calculation.

Check both pre-tax and after-tax compounding with the same net return. Hold recognized gains constant and toggle only restored borrow, then only roll cost. Verify the chart receives the same amounts, including the zero-cost control when the scenario carries no overnight contracts.

## Research value

2 + 2 + 2 + 1 — Ignoring short rolls or retaining displaced borrow can reverse the modeled cost difference between funds and contracts.

## Project evidence

- [Charging negative overnight weights and restoring replaced costs](../../cases/study-futures-carry-bridge.md)

## Related techniques

- [Computing simulated tax from recognized gains](../tax/realized-tax-base.md)
- [Separating spread, slippage and borrow](../execution/cost-ladder.md)
- [Switching between proxies without doubling exposure](../execution/instrument-migration.md)
