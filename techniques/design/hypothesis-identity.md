# Reconciling renamed hypotheses across independent research logs

Keep independent proposals distinct even when two researchers reuse a number. Store a local key such as (origin, revision, proposal ID) and a separate record for the economic rule. A test run links the exact implementation to that rule. A rename adds an alias to the rule. A changed entry clock creates a variant with a parent link.

## A collision and a rename

Imagine two analysts independently numbering their next proposal 210. One buys short-term pullbacks in an uptrend. The other replaces an on-off volatility gate with a linear exposure ramp. A simulator takes the second proposal as 215 and gives its optional direction filter a separate suffix. Grouping by number would attach the pullback verdict to the ramp, count the ramp twice and obscure the direction-only control.

Store a record linking the scout’s ramp to the simulator’s ramp with their exact input timing and the handoff receipt. Keep the pullback record separate, even when both results are rejections.

## When two records describe the same test

Compare the input timestamps, universe, parent implementation, transformation, side, holding period and order eligibility. Keep the original labels in their own namespaces. Merge experiment results only when both the resolved instructions and the input snapshot agree. A handoff can establish intent without proving that two runs were identical.

## Research value

1 + 2 + 0 + 1 — A renamed experiment can otherwise be counted twice or inherit an unrelated verdict.

## Project evidence

- [Reconciling renamed hypotheses across independent research logs](../../cases/study-hypothesis-identity.md)

## Related techniques

- [Tracking reused data and sign reversals](../design/selection-history.md)
- [Counting decisions a rule actually changes](../design/intervention-counts.md)
- [Freezing a hypothesis before validation](../design/frozen-tests.md)
