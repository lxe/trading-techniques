# Freezing a hypothesis before validation

Freeze the experiment before loading its evaluation dates. A simulator must be able to compute the verdict from stored fields even if the person who proposed the signal is unavailable. The following is an illustrative specification for a one-session filing signal.

| Field | Fixed value |
|---|---|
| Event | First public receipt of a filing, deduplicated by accession ID |
| Entry | First regular-session open strictly after receipt plus 15 minutes |
| Exit | Next regular-session open, with the same fill rule |
| Control | Equal dollars of a broad equity fund on the same two opens |
| Eligibility | Both legs have executable prices and pass the same liquidity check |
| Gate | At least 30 eligible pairs and positive mean paired net return at both normal and doubled costs |

Save the eligible universe as known on each date, the data snapshot, the code revision and the resolved cost schedule. Apply costs to both legs. Keep excluded events with reason codes, especially when an exit is missing. If an open position cannot be valued, flag the simulation as incomplete instead of silently discarding the trade.

## An undersized sample

With 19 eligible pairs, report insufficient coverage even if all 19 beat the control. Extending the window until the count or result looks favorable introduces another selection decision. Record the original verdict and create a new experiment for a revised window.

## Research value

0 + 2 + 0 + 1 — Writing the rejection rule before validation is a routine safeguard against moving the cutoff after seeing results.

## Project evidence

- [Overnight shock continuation](../../cases/overnight.md)
- [Cross-sectional perpetual futures momentum](../../cases/crypto.md)

## Related techniques

- [Tracking reused data and sign reversals](../design/selection-history.md)
- [Separating a signal from passive exposure](../design/matched-controls.md)
- [Reconciling renamed hypotheses across independent research logs](../design/hypothesis-identity.md)
- [Locking a structurally different finalist before validation](../optimization/distant-finalist.md)
