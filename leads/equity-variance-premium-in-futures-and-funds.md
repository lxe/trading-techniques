# Equity variance premium in futures and funds

**Lead L078A**

Expensive equity options might identify periods when investors are better compensated for equity risk.

## Proposed rule

At the weekly rebalance, use the prior VIX close squared in decimal units minus annualized variance from 21 sessions. Compare equity and Treasury exposure in futures with a separate implementation using total-return fund proxies.

## Comparison

Check that perturbing the current VIX cannot alter the decision. Compare with matched controls after costs in both implementations.

## Recorded result

In 2015–2026 the futures implementation returned excess Sharpe of 0.125 at base costs and 0.114 under stress. Fund proxies reached 0.216 and 0.198. All sixteen paired control tests failed.

## Research value

1 + 2 + 2 + 1 — The fund proxy scored better than futures, yet neither implementation established an advantage under paired testing.

## Project evidence

- [Timing equity exposure with an implied-minus-realized variance proxy](../cases/study-implied-realized-variance.md)

## Related techniques

- [Timing equity exposure with an implied-minus-realized variance proxy](../techniques/signals/implied-realized-variance.md)

## Related leads

- [Variance premium rotation between stocks and bonds](variance-premium-rotation-between-stocks-and-bonds.md)
