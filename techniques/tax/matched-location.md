# Comparing account placement at matched portfolio exposure

An asset-location experiment changes which account holds each strategy while keeping the combined portfolio comparable. Treat the tax model, contribution limits, eligible instruments and ability to move funds between accounts as explicit scenario inputs.

## Construct two allocation tables

Give every account a row and each strategy a column. Row sums must fit the capital available in each account. Column sums must match the target exposure across accounts. For leveraged or hedged strategies match economic exposures as well as invested dollars, including collateral and idle cash.

Suppose two simulated accounts hold 70 and 30 units. The combined target is 50 units of broad equities, 30 of trend trading and 20 of bonds.

| Allocation | Equities | Trend | Bonds |
|---|---:|---:|---:|
| Account A, proportional | 35 | 21 | 14 |
| Account B, proportional | 15 | 9 | 6 |
| Account A, concentrated | 50 | 0 | 20 |
| Account B, concentrated | 0 | 30 | 0 |

Both portfolios start with identical exposure. After unequal returns, account B might hold only 24 units while the new trend target remains 30. The experiment must either fund six trend units in A, record a permitted transfer or report an unmatched allocation. Silently restoring B to 30 invents capital.

## Attribute the difference

Replay the same dated signals under both placements with identical account tax parameters first. Compare combined holdings, trades, costs and cash after each rebalance. Explain any difference before applying distinct parameters. When account constraints force substitute instruments, run a separate comparison with the same substitutes in both portfolios.

Merge execution timestamps across accounts to flag overlapping trades in instrument groups specified by the scenario. Test an automated reinvestment in one account during a modeled restriction in the other. If a conflict prevents matching the target, report the exposure shortfall alongside terminal wealth.

## Research value

2 + 2 + 1 + 1 — An unchanged headline allocation can conceal transfers or exposure drift that make an account-placement comparison meaningless.

## Method reference

- [IRS ruling on replacement purchases in retirement accounts after a taxable loss](https://www.irs.gov/pub/irs-drop/rr-08-05.pdf)

## Project evidence

- [Account placement with constant combined weights](../../cases/study-matched-location.md)

## Related techniques

- [Separating replacement value from reducing incumbent exposure](../portfolio/scaled-incumbent.md)
- [Separating a signal from passive exposure](../design/matched-controls.md)
- [Tracing settled funds through each purchase](../execution/settlement-replay.md)
