# Detecting distinct settings that produce the same return path

Count distinct portfolio behaviors separately from distinct settings. Parameters can change without moving a single order, especially when a cap or eligibility filter binds first.

Concatenate the complete normal and stressed daily return vectors in a fixed order, round at a documented precision and hash the resulting bytes. Keep every attempted setting in the trial ledger. Use the digest only to limit parent duplication and measure whether parameter changes reach the portfolio.

One portable encoding uses a fixed ascending calendar, includes zero-return days and rejects nonfinite values. Convert both arrays to little-endian 64-bit floats, round to ten decimal places, and normalize negative zero before hashing. Store the encoding version and calendar identifier. Compare the actual rounded arrays when a digest matches.

Suppose two range multipliers differ but the opening price always clears both thresholds or neither. The two settings may trade identically. In one 9,216-row search, 9,207 paired path fingerprints remained at ten decimal places. Across eight runs there were 73,651 fingerprints for 73,728 distinct parameter tuples. A run-local counter misses repeats across restarts.

## Limits of path equality

Identical net returns can conceal offsetting differences in turnover, gross exposure or fees. Rounding is also a convention. Changing precision changes the definition of equivalence.

Recompute a sample using the same date order, floating type and rounding. Compare orders and risk metrics for colliding paths before treating two strategies as interchangeable. Keep random-arm proposals in the multiplicity count even if their returns duplicate a parent.

## Research value

2 + 3 + 1 + 0 — Many different settings can produce identical trades and misleading search diversity.

## Project evidence

- [Parent selection and exploration controls](../../cases/optimizer-breed.md)

## Related techniques

- [Encoding a search grid without replacement](../optimization/grid-encoding.md)
- [Counting decisions a rule actually changes](../design/intervention-counts.md)
- [Increasing mutation after a stagnant search block](../optimization/adaptive-exploration.md)
- [Limiting the number of parents from one parameter family](../optimization/family-quota.md)
- [Locking a structurally different finalist before validation](../optimization/distant-finalist.md)
- [Genetic search, uniform sampling and the cost of screening out candidates](../../guides/optimizer.md)
