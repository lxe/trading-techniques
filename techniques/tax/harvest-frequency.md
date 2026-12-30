# Testing the incremental effect of loss-harvesting frequency

A loss-harvesting rule sells a losing holding early and usually changes what the strategy owns next. To measure its incremental effect, separate the original strategy’s scheduled exits from the extra trades caused by scanning for losses.

## Freeze the replacement decision

For a synthetic experiment, use a monthly portfolio that buys ten stocks and retains incumbents ranked in the top twenty. At each eligible close flag positions whose marked price is at least 5% below their modeled acquisition cost. At the next eligible trade sell flagged positions and replace them with the next available ranked name. Forbid repurchase for 31 calendar days as a strategy parameter. Resolve replacement ties by a stable identifier.

Run three versions with identical starting lots and prices. The first follows the normal ranking. The second scans only at monthly selection. The third also scans every Friday. Add a waiting-period-only control to measure what the repurchase restriction does by itself.

## A sale that would have happened anyway

A position cost $1,000, falls to $940 on Friday and reaches $930 at Monday’s regular rebalance. It would leave the portfolio on Monday because its rank fell to 22. Selling Friday realizes a $60 loss, but the control realizes $70 three days later. Crediting the entire $60 to the additional scan mistakes a timing difference for incremental loss realization.

Track the replacement’s return, trading costs and any missed repurchase through a common liquidation date. Compare ending wealth before and after applying the modeled charges. Count how many trades moved by only a few days. Reverse the trigger to select gains of the same magnitude and vary the cutoff. A result that also appears before tax or with the opposite trigger needs a trading explanation.

## Research value

2 + 2 + 1 + 1 — A frequency comparison exposes losses that the ordinary strategy would already realize and returns earned by replacement holdings.

## Project evidence

- [Loss harvesting at monthly and weekly reviews](../../cases/study-harvest-frequency.md)

## Related techniques

- [Replaying tax lot selection across accounting periods](../tax/lot-replay.md)
- [Testing direction with inverted and delayed signals](../design/inverted-controls.md)
- [Testing a neighborhood around a cutoff](../validation/threshold-neighborhood.md)
