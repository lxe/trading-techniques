# One intraday entry with no direction changes

**Lead L196**

A second trade on the same day might add costs after a failed breakout.

## Proposed rule

Allow one QQQ entry per session and forbid reversing to the opposite side. Preserve the original exit and daily reset.

## Comparison

Count dates when the restriction actually binds before comparing return statistics.

## Recorded result

Only two days changed over ten years. Sharpe changes ranged from −0.001 to 0.004.

## Research value

1 + 2 + 1 + 1 — Only two affected sessions in a decade expose how little the entry limit actually changes.

## Project evidence

- [Execution switches that rarely bind](../cases/sparse.md)

## Related techniques

- [Counting decisions a rule actually changes](../techniques/design/intervention-counts.md)
- [Isolating the value of liquid reserves](../techniques/portfolio/cash-funding.md)
- [Checking which components ran during a stress window](../techniques/validation/stress-coverage.md)
