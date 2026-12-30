# Opening continuation after an overnight shock

**Lead L107**

A reversal test that lost consistently suggests a separate continuation hypothesis exposed to selection bias.

## Proposed rule

Keep the overnight interval fixed at prior 16:00 through 08:30 Eastern. Trade in the move’s direction at 09:31 or 09:32, closing at 10:25. Compare stock index funds and S&P futures with a later 09:31 signal cutoff.

## Comparison

Treat the sign flip as a fresh trial. Check an earlier independent window, freeze parameters for later dates and retest without costs.

## Recorded result

Following the overnight move at 09:31 Eastern produced 1.133 Sharpe in S&P 500 futures over 2020–2024 and −0.383 over 2025–2026. On 62 later downside signals, mean profit reversed from the earlier 10.6 basis points to a loss of 4.2.

## Research value

1 + 2 + 1 + 1 — The separate downside sample shows why a profitable opposite direction discovered in one test needs a fresh period.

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
