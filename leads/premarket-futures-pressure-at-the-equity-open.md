# Premarket futures pressure at the equity open

**Lead L106**

Overnight positioning and premarket order flow may produce different opening responses.

## Proposed rule

Measure S&P and Nasdaq futures moves from 08:30 to 09:30 Eastern separately from prior 16:00 to 08:30. Trade 09:31–10:25. Compare premarket continuation and reversal, broad continuation and reversal of overnight inventory pressure.

## Comparison

Verify contract identity, delay the score 252 trading days and remove the five strongest months.

## Recorded result

All four 2020–2024 opening trades weakened the combined portfolio. Premarket continuation scored −0.683 Sharpe. Reversal reached 0.283 but fell to −0.322 after removing the five best months. The favorable opposite direction of the overnight trade was discovered after testing.

## Research value

1 + 2 + 1 + 1 — Distinct premarket windows reveal how easily an unsuccessful trade can suggest a profitable sign reversal after inspection.

## Project evidence

- [Overnight shock continuation](../cases/overnight.md)

## Related techniques

- [Keeping futures signals on identifiable contracts](../techniques/data/contract-identity.md)
- [Freezing a hypothesis before validation](../techniques/design/frozen-tests.md)
- [Separating a signal from passive exposure](../techniques/design/matched-controls.md)
- [Tracking reused data and sign reversals](../techniques/design/selection-history.md)
- [Separating spread, slippage and borrow](../techniques/execution/cost-ladder.md)
- [Conditioning new entries on the overnight gap](../techniques/signals/gap-alignment.md)
- [Standardizing an overnight move for a cash-open test](../techniques/signals/overnight-shock.md)
- [Testing that later prices cannot change submitted orders](../techniques/simulation/fill-perturbation.md)
- [Paired block intervals for incremental performance](../techniques/validation/paired-bootstrap.md)
