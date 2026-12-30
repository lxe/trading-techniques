# Skipping equity exposure after strong closes

**Lead L037**

A close near the session high may precede a reversal even during an otherwise favorable trend.

## Proposed rule

For SPY and QQQ separately, compute range position at 15:58 Eastern. If it exceeds 80%, 85% or 90%, replace that fund’s normal allocation with BIL for the next trading day.

## Comparison

Compare the unchanged equal-weight allocation with independently buying one-day dips below 10% range position using unused cash. Account for both legs of each switch.

## Recorded result

Skipping strong closes cut Sharpe from 1.121 to 0.947–1.036 at two basis points over 2008–2026. Turnover rose from 26 to 106–158 times capital.

## Research value

0 + 2 + 1 + 1 — A one-day switch to bills more than quadrupled turnover and lowered Sharpe.

## Sources

- [Quantpedia review of internal bar strength from 2013 to 2026](https://quantpedia.com/buy-the-panic-skip-the-euphoria-the-internal-bar-strength-effect-thirteen-years-later-2013-2026/)
