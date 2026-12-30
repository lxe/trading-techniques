# Encoding a search grid without replacement

Give every parameter an ordered list of legal values. Sample integer indices and use their tuple as the key for the whole experiment. Decode once at the simulator boundary. Insert the incumbent and every previous proposal before drawing the first population of a restart. Record the number of rejected draws so exhaustion is visible.

With six checkpoint offsets, twelve range multipliers and six more axes of sizes 4, 13, 2, 2, 8 and 5, the search has 599,040 nominal points. Excluding one anchor leaves 599,039. An eight-run budget of 73,728 covers just over 12% of the grid. A direction cap of two is index one in the list [1, 2].

## A compact worker key

For grid sizes [2, 3, 4], encode indices [1, 0, 2] as `(1 × 3 + 0) × 4 + 2 = 14`. To decode, take the remainder modulo four and divide by four using integer division. Repeat with three, then two, and reverse the remainders. Store the ordered value lists with each experiment. A key can refer to a different setting if the list order changes.

Generating decimal multipliers by repeated addition can give two keys to the same economic setting. Independent process-local sets can also admit the same trial in different workers.

Round-trip every value through the saved grid, reject out-of-grid defaults and merge all prior ledgers before counting unique tuples. Check that the anchor never appears in a proposal row. Fail a restart if the old gene order or domains are incompatible.

## Research value

1 + 2 + 0 + 1 — Integer coordinates make duplicate trials and incompatible restarts easy to spot.

## Project evidence

- [Paired genetic and uniform search](../../cases/optimizer-grid.md)

## Related techniques

- [Counting selection opportunities and stress reruns](../validation/trial-counts.md)
- [Matching the effective strategy configuration](../design/resolved-baselines.md)
- [Reconstructing a genetic search from its parents](../optimization/tournament-breeding.md)
- [Detecting distinct settings that produce the same return path](../optimization/path-deduplication.md)
- [Genetic search, uniform sampling and the cost of screening out candidates](../../guides/optimizer.md)
