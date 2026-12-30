# Relaxing the intraday gross exposure cap

**Lead L201**

A configured maximum may be irrelevant if margin constraints bind first.

## Proposed rule

Vary maximum intraday gross exposure between 2 and 2.5 times capital. Separately raise the intraday allocation to 85%.

## Comparison

Record the binding constraint on each requested order and compare all three cost levels.

## Recorded result

Available margin already constrained gross exposure near two times capital. Raising the allocation to 85% reduced Sharpe by 0.007, 0.006 and 0.016.

## Research value

2 + 3 + 1 + 1 — Margin already limits exposure, explaining why increasing the configured gross ceiling adds little.

## Project evidence

- [Execution switches that rarely bind](../cases/sparse.md)

## Related techniques

- [Counting decisions a rule actually changes](../techniques/design/intervention-counts.md)
- [Isolating the value of liquid reserves](../techniques/portfolio/cash-funding.md)
- [Checking which components ran during a stress window](../techniques/validation/stress-coverage.md)
