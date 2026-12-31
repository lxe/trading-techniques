# Trading commodity curve momentum as calendar spreads

**Lead L043**

A change in relative contract returns may persist independently of outright commodity direction.

## Proposed rule

At month-end compare front and second compounded returns over 126 or 252 sessions in ten commodities. Next session buy front and sell deferred when the difference is positive, reversing when negative. Scale by 60-day spread volatility. Exclude contract-switch jumps using matched identifiers.

## Comparison

Compare positive signals only with opposite three-contract tails and measure correlation with outright commodity positions.

## Recorded result

The nine variants scored −0.230 to 0.304 Sharpe in 2016–2026 at two, four or six basis points. Both 2016–2019 and 2025–2026 were negative.

## Research value

2 + 2 + 1 + 1 — Matching contracts through rolls isolates the calendar spread return across three cost settings and two losing periods.

## Related leads

- [Commodity calendar spreads by basis direction](commodity-calendar-spreads-by-basis-direction.md)

## Sources

- Curve Momentum · `src-05b657866aa1`
- Basis-Momentum · `src-b58d5b65d0e1`
- Spreading Returns · Section III of Basis-Momentum · `src-cd94378b8c8b`
