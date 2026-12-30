# Preventing reuse of replacement units across loss matches

A single purchase can fall after one loss and before another. In a simulation allowing each replacement unit to absorb only one deferral, both searches must draw on the same inventory.

For an offline audit, sort fills by effective date and execution sequence. In a first pass, split reversals into closing and opening quantities. A purchase of 80 against a short of 50 creates just 30 potential long replacements. Give each eligible opening fill an available quantity and maintain separate lists for long and short openings.

When a loss reserves a future replacement, decrement that availability immediately. Record the reserved quantity, loss per unit and any inherited holding time. When the opening fill arrives, materialize the reserved slices as already used. Only its untouched balance remains available to a later search. Persist the reservations and remaining quantities together across restarts.

## One replacement between two losses

Suppose two old 100-share lots cost $100 and $110 per share. A highest-cost-first sale of 100 at $90 produces a $2,000 loss. The next day buy 100 at $50. All those shares absorb the initial deferral and acquire a basis of $70 each. Another sale of 100 at $90 disposes of the remaining $100 lot and loses $1,000.

With no other eligible replacements, total deferral is $2,000. Reusing yesterday’s purchase would incorrectly raise it to $3,000. Check the recognized loss, the remaining lot’s basis and the absence of outstanding reservations together.

Keep future-fill searches inside retrospective accounting. A strategy making decisions as of the first sale can only record a provisional loss until later events resolve it. Never expose the completed retrospective match to that earlier decision.

## Research value

3 + 3 + 2 + 1 — A purchase between two loss sales can match in both directions. Reserving its units as soon as the first sale claims them prevents a second deferral.

## Method reference

- [IRS Publication 550 on investment income, wash sales and contract marks](https://www.irs.gov/publications/p550)


- [US Treasury regulation on matching replacement shares after a loss](https://www.law.cornell.edu/cfr/text/26/1.1091-1)

## Project evidence

- [One purchase shared by two matching windows](../../cases/study-replacement-capacity.md)

## Related techniques

- [Splitting a partially matched replacement lot](../tax/partial-basis-split.md)
- [Ordering replacement candidates independently of disposal selection](../tax/acquisition-priority.md)
