# Partial intraday size just above the volatility cutoff

**Lead L180**

A hard eligibility threshold may allocate too much to trades near the edge of a quiet market.

## Proposed rule

Use prior VIX to increase intraday size from a 35% floor at 13.5 to full size at 17.5. Also test a 12.5–16.5 interval against the original binary 13.5 cutoff.

## Comparison

Compare trade counts, growth and Sharpe at three cost settings. Check 2023–24 separately because smaller positions also reduced growth in calm conditions.

## Recorded result

The 35% floor preserved all 564 trades. At doubled and tripled costs intraday Sharpe rose by 0.033 and 0.061, while standalone annualized growth fell from 10.69% to 10.12%.

## Research value

2 + 2 + 1 + 1 — Holding trade count constant reveals the exchange between lower growth and improved stressed Sharpe.

## Related leads

- [Skipping recent sessions in a stock ranking](skipping-recent-sessions-in-a-stock-ranking.md)
