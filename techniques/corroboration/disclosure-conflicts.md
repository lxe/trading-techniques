# Adjudicating conflicting disclosure dates across public archives

Two disclosure archives can label the same transaction with different days because one uses the filing date, another the regulator's acceptance timestamp and a third the next trading session. Resolve the event identity before assigning an availability date.

## Match independently of the disputed field

For a Form 4 comparison, start with accession, issuer and direction. Keep the source version and original row keys. One document can include several purchases and sales, so reconcile line counts or group by the actual unit used in the strategy. An issuer-day vote and a count of transactions need different aggregation.

Outer-join the source inventories on the stable keys. Exclude the disputed date from this first join. A date correction would otherwise appear as a removal and a new filing. Keep separate counts for one-sided records, ambiguous matches, matched dates and conflicting dates. Compare archived releases of the same provider to distinguish later revisions from differences between providers.

## Adjudicate with a primary record

For each conflict type, inspect an original filing or regulator acceptance record. Preserve both local time and UTC. Record the transaction date, filing label, acceptance, dissemination, first receipt and processing completion as different facts. An acceptance at 16:59:57 Eastern is too late for a 16:00 decision that day even if both share the filing date. An acceptance timestamp also leaves downstream delivery latency unresolved.

A historical check found 3,483 conflicting dates among 321,608 matched or candidate keys. A deliberately selected discrepancy spanned 258 days. Adding two days to every label cannot repair that example. Use a random sample in addition to extreme conflicts if estimating an error rate.

For each disagreement, count decision cutoffs between the earliest and latest plausible availability. Rebuild the affected ranking under both bounds. If the timing remains unresolved, quarantine the observation under the predeclared eligibility policy and report how many decisions depend on that exclusion.

## Research value

2 + 2 + 1 + 1 — An arbitrary filing lag cannot correct a date that denotes an entirely different disclosure event.

## Method reference

- [SEC insider transaction datasets](https://www.sec.gov/data-research/sec-markets-data/insider-transactions-data-sets)
- [Arkanum Form 4 archive](https://huggingface.co/datasets/maximaripov/us-insider-trades-sec-form-4)
- [XOOMAR Form 4 archive](https://huggingface.co/datasets/XOOMAR/sec-form-4-insider-transactions)

## Project evidence

- [Form 4 dates checked against regulator records](../../cases/corroboration-disclosure-conflicts.md)

## Related techniques

- [Auditing the first observable filing](../data/filing-time.md)
- [Checking whether two market archives share the same upstream data](../corroboration/vendor-lineage.md)
- [Auditing public source code for backdated news arrivals](../corroboration/news-adapter-clock.md)
