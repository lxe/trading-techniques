# Finding calendar shortcuts in strategy code

A rule that changes behavior in a particular historical year can encode hindsight. Inventory hard-coded cutoffs before a release and trace each one to the information available at the decision time.

## Static inspection

Parse the strategy modules and walk their syntax trees. In Python, collect calls to date and datetime with a literal year, and comparisons containing both a year attribute and an integer within the study’s calendar range. Record the expression, source location, enclosing function and which output it can change.

Review cutoffs by purpose. A replay start date controls the test interval. A listing date can control access to an instrument. A hard-coded date that switches the preferred ranking formula needs independent justification. Scope exceptions to the exact operation and recorded reason. A blanket exemption for an accounting module can hide a later trading rule added there.

## Testing the source of the change

Suppose a fourth signal became available halfway through 2018. Build a replay with the same three older inputs and move the fourth signal’s release forward by two sessions. The transition should follow the first eligible observation. Then withhold that signal beyond the calendar boundary and check that the three-input fallback persists.

Include a deliberate year comparison, a date constructor, a parsed string and a threshold supplied in configuration in the audit fixtures. A basic syntax scan catches only the first two. Inventory constants and configuration separately, and use the shifted-release test to check behavior that static inspection cannot resolve.

## Research value

1 + 2 + 1 + 0 — A date scan narrows manual review to a small set of branches, while a moved release date tests what actually drives the transition.

## Project evidence

- [Year comparisons and exceptions in a release scanner](../../cases/study-calendar-literal-audit.md)

## Related techniques

- [Auditing the first observable filing](../data/filing-time.md)
- [Checking data eligibility before a simulation starts](../data/data-eligibility-matrix.md)
- [Precomputing a feature panel for pre-close decisions](../simulation/causal-feature-panel.md)
