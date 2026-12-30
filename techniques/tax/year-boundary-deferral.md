# Separating year-end sale timing from delayed payment

Moving a profitable sale across a reporting boundary changes both the liquidation price and the date of a modeled payment. Measure these effects separately before attributing any return to deferral.

## A four-run comparison

Freeze eligible decisions before reviewing the next year’s prices. As an example, flag ordinary reductions from December 20 through 31 with unrealized gains above 2%. Defer only those reductions to the first eligible opening in January. Keep protective exits active throughout the delay.

| Run | Trading schedule | Payment schedule |
|---|---|---|
| Reference | Original | Original |
| Exposure only | Delayed sales | Fixed reference cash payments |
| Payment only | Original | Shift the payment on qualifying gains |
| Combined | Delayed sales | Recalculate payments on actual fills |

The middle runs are attribution experiments. Keep a separate cash ledger for the hypothetical payments and record any funding shortfall. The combined run must satisfy the actual modeled account limits.

For example, suppose a hypothetical $2,000 charge moves back exactly one year. If the reserved cash earns 4% net over that year, the payment-only effect is $80. A $500 price drop on the retained holding before January changes trading profit independently. A smaller assessed payment after that loss cannot make the decline disappear.

## Check for seasonal exposure

Move the same holding extension to the end of November without changing payment dates. Also compare positions just below and above the gain threshold. Report the number and value of sales actually delayed, the additional days exposed and terminal wealth after all modeled payments have settled. If the comparison ends in December, include the outstanding obligation in both runs.

## Research value

2 + 2 + 1 + 0 — A payment-only counterfactual prevents seasonal price drift from being counted as the benefit of postponing a sale.

## Project evidence

- [December winning sales moved into January](../../cases/study-year-boundary-deferral.md)

## Related techniques

- [Measuring the interaction between two portfolio changes](../optimization/factorial-interaction.md)
- [Monthly rebalance sensitivity to exchange session offsets](../validation/monthly-session-offsets.md)
- [Separating a signal from passive exposure](../design/matched-controls.md)
