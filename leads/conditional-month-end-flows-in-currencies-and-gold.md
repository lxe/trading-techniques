# Conditional month-end flows in currencies and gold

**Lead S1336**

Portfolio rebalancing may affect currencies and gold alongside stock and bond allocations.

## Proposed rule

Extend the conditional month-end rebalancing screen to a basket of four currency markets and separately to gold. Use consistent business-day counting and record which assets carry positions through each month boundary.

## Comparison

Compare each non-equity expression with a shifted calendar window. Verify that the effect remains after separating common dollar exposure.

## Recorded result

The month-end rule applied to currency futures and gold produced Sharpe ratios between −0.132 and −0.034 over 22 years. The non-equity extension was rejected.

## Research value

0 + 1 + 0 + 1 — The currency and gold extension loses across variants, but the conditional trigger is incomplete.

## Related techniques

- [Estimating rebalancing pressure from portfolio drift](../techniques/signals/allocation-drift.md)

## Related leads

- [Conditional stock and bond rebalancing flow](conditional-stock-and-bond-rebalancing-flow.md)
- [Quarter-boundary pressure outside equities](quarter-boundary-pressure-outside-equities.md)
