# Rate futures trend signals across a benchmark transition

**Lead S6016**

Switching from Eurodollar to SOFR futures can introduce a false trend if a curve index moves among thin serial contracts.

## Proposed rule

Build a 252-session trend on the fourth listed maturity. Inspect trading volume and calendar gaps on the third and fourth contracts. Rebuild the series on complete expected sessions and check the SOFR-only history from 2019.

## Comparison

Compare quarterly expiries with the mechanically fourth-listed expiry. Inspect annual contributions after aligning exchange calendars and charge both roll legs.

## Recorded result

The original series scored 1.01 development Sharpe. Some monthly serial contracts traded only 27 to 74 contracts per day. Roughly 30% of the expected Eurodollar sessions were missing. The later SOFR-only result depended on 2020 and 2022.

## Research value

2 + 3 + 2 + 1 — A maturity index hid both a contract-selection problem and missing observations during a benchmark transition.

## Related techniques

- [Keeping futures signals on identifiable contracts](../techniques/data/contract-identity.md)

## Related leads

- [Policy-rate momentum and Treasury curve slopes](policy-rate-momentum-and-treasury-curve-slopes.md)
- [Using neighboring futures markets to predict trends](using-neighboring-futures-markets-to-predict-trends.md)
