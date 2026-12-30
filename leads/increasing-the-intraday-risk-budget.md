# Increasing the intraday risk budget

**Lead S4855**

A component with low correlation to daily holdings may support a larger allocation.

## Proposed rule

Increase the existing intraday allocation by factors between 1.15 and 1.35 while preserving the daily portfolio weights and overnight borrowing constraint. Recompute trades and turnover for each setting.

## Comparison

Repeat at two and three times execution costs. The apparent improvement at base costs disappeared as intraday slippage increased.

## Recorded result

A larger intraday allocation improved portfolio Sharpe by 0.025–0.044 at baseline costs. Its advantage shrank to 0.001–0.003 at doubled costs and became a loss of 0.019–0.052 at triple costs.

## Research value

1 + 3 + 1 + 1 — Cost stress turns a larger intraday allocation from an apparent improvement into a portfolio loss.

## Related leads

- [Allocating risk between daily and intraday strategies](allocating-risk-between-daily-and-intraday-strategies.md)
- [Relaxing the intraday gross exposure cap](relaxing-the-intraday-gross-exposure-cap.md)
