# Distinguishing daily crisis deductions from stressed fill costs

Measure two distinct risks during stressed markets. A daily haircut tests how much extra loss a recorded return stream can absorb. An execution replay tests how a more expensive fill changes cash, positions and subsequent orders.

## Specify the stress clock

Freeze the indicator, threshold, equality rule and missing-data treatment. For example, flag a session if the prior published volatility close is at least a preset level. Record an unavailable observation as unknown. For a direct comparison, use that same session flag in both experiments. A separate intraday version can use the latest indicator available before each fill.

## Apply the two interventions

For a flagged day subtract `haircut_bp / 10,000` from the daily fractional return. Compound this series without recomputing trades. Eight basis points on $100,000 of opening equity removes $80 even when the portfolio did not trade.

For the fill replay, let the base one-way charge be c basis points of absolute filled notional. When the stress multiplier changes from m₀ to m₁, the incremental cost on an otherwise identical fill is

```text
abs(filled quantity × price × multiplier per contract) × c × (m₁ − m₀) / 10,000
```

Use a common currency. Apply the cost once, either as a worse execution price or as an explicit charge. Include buys and sells in turnover. Recompute affordability, later quantities and any rejections using the updated ledger.

At c = 1 and stress multipliers of three and five, a $10,000 fill costs $2 more. The same increase costs $80 on $400,000 of turnover and zero on an idle day. If the two ledgers diverge, distinguish cost differences on matched fills from changes caused by altered trading.

Report flagged and unknown sessions, filled notional, incremental charges and final drawdown for both treatments. Test the threshold itself, a missing prior close and a flagged day with no orders.

## Research value

1 + 1 + 0 + 1 — A portfolio haircut provides a cheap stress bound with limited execution detail.

## Method reference

- [Critiquing ten intraday strategy backtests, 2012–2026](https://www.reddit.com/r/algotrading/comments/1ytftrt/)
- [Hourly long-only ETH backtest, 2016–2026](https://www.reddit.com/r/algotrading/comments/1yb86lu/)

## Project evidence

- [Distinguishing daily crisis deductions from stressed fill costs](../../cases/study-crisis-return-haircut.md)

## Related techniques

- [Separating spread, slippage and borrow](../execution/cost-ladder.md)
- [Checking which components ran during a stress window](../validation/stress-coverage.md)
