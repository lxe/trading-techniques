# Independent replay of a netted calendar allocation

**Lead S1594**

An apparent improvement may disappear when all strategies share the same cash, bill holdings and execution clock.

## Proposed rule

Use prior-session observations, integer orders and a unified ledger for equity positions and BIL. Compare the netted month-end allocation under a 95.5% cap with the unchanged daily account across seven- and twelve-year windows, two capital scales and normal or doubled costs.

## Comparison

Use a midmonth placebo and paired intervals for incremental growth and Sharpe. Require consistent evidence across windows.

## Recorded result

On a unified ledger, the netted equity overlay increased twelve-year excess-return Sharpe by 0.053–0.059 at baseline costs across two capital scales. All twelve-year 95% intervals included zero. The seven-year doubled-cost test lost to the matched passive allocation at both scales.

## Research value

2 + 3 + 2 + 1 — A unified account exposes uncertain gains across capital scales and losses to passive exposure under doubled costs.

## Related techniques

- [Testing portfolio conservation independently of the execution engine](../techniques/simulation/ledger-conservation.md)
- [Paired block intervals for incremental performance](../techniques/validation/paired-bootstrap.md)

## Related leads

- [Adding calendar strategies without displacing the core](adding-calendar-strategies-without-displacing-the-core.md)
