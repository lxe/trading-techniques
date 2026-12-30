# Limiting the number of parents from one parameter family

Limit the number of parents that share a coarse parameter pattern when a search starts producing close relatives. A family is a user-defined group of settings. Keep the ranking unchanged so the effect of the quota is visible.

Sort by descending score and stable proposal ID. Skip any return path already admitted. Compute the family key and skip full families. Only then mark the path as seen and increment its family count. Otherwise a rejected setting can block a valid representative from another family.

A key might combine checkpoint offset, filter cutoff, lunch flag and a coarse bucket of the reentry buffer. With a cap of four, a 64-parent pool requires at least sixteen represented families to fill. When the top twelve candidates share a family, eight yield their places to lower-ranked alternatives even if all twelve have distinct paths.

If the list ends early, sample from the smaller pool with replacement. If the pool is empty, draw a fresh population. Declare this policy before comparing it to an unrestricted run.

## Checking effective diversity

Bucket boundaries can manufacture diversity. Two nearly identical buffers may straddle a bucket while very different position limits share the same key. Later restarts also face a depleted grid.

Print the number of eligible and admitted parents by family. Test the underfilled-pool case. Compare a capped and uncapped policy on matched unused populations before attributing a gain to diversity. Retain separate counts for distinct paths and distinct family keys.

## Research value

1 + 2 + 1 + 0 — Parent quotas matter only when a few related configurations crowd out exploration.

## Project evidence

- [Parent selection and exploration controls](../../cases/optimizer-breed.md)

## Related techniques

- [Detecting distinct settings that produce the same return path](../optimization/path-deduplication.md)
- [Testing a neighborhood around a cutoff](../validation/threshold-neighborhood.md)
- [Genetic search, uniform sampling and the cost of screening out candidates](../../guides/optimizer.md)
