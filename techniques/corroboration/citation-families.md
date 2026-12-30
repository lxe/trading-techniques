# Counting independent studies across papers, repositories and forum threads

A search result identifies a place where a claim appeared. To count independent tests, distinguish the underlying work, each version of it and the data and code behind its results. A publisher page, a DOI and three discussions of the same paper may describe one empirical result.

## Collect sources by claim

Write the claim in terms that could fail. For example, “Treasury prices rise between the open after an auction and the fourth subsequent open” is narrow enough to check. Search for the mechanism, the event name and contradictory findings separately. Follow citations backward to the original study and forward to commentaries, code and reanalyses. Record the query, collection date, sort order and coverage limits so a popular thread cannot silently define the sample.

For every hit, retain a safe public URL, the exact title when available, document date, version, location of the claim and how much was inspected. A title-only hit can guide another search. It cannot supply a missing holding period.

## Merge aliases while preserving revisions

| Observation | How to record it |
|---|---|
| DOI and publisher page agree on report number, authors and title | One work with two access routes |
| Same paper before and after a changed sample end | Two versions under the work, each with its own result |
| Forum comment linking the paper | Separate commentary pointing to the same result |
| New implementation on the same returns | Independent implementation check with shared market observations |
| Same procedure on new dates | A test of time stability if those dates were untouched |

Canonicalize forum URLs by site and thread identifier. Keep the comment locator on the claim record. Remove tracking parameters, preserving parameters that select a document or vintage. Merge unmatched titles provisionally only after checking authors, dates and identifiers.

For the Treasury example, the report page and DOI below point to one staff report. The earlier journal paper is a second work. Before calling it an independent sample, compare market dates, inputs and return definitions. Report unresolved dependencies explicitly.

## Research value

1 + 2 + 0 + 0 — Counting mirrors and syndicated links as independent studies inflates apparent support for a mechanism.

## Method reference

- [New York Fed staff report 1188](https://www.newyorkfed.org/research/staff_reports/sr1188)
- [DOI for the same staff report](https://doi.org/10.59576/sr.1188)
- [Earlier journal article on Treasury auctions](https://academic.oup.com/rfs/article-abstract/26/8/1891/1589893)

## Project evidence

- [Parallel references to one Treasury study](../../cases/corroboration-citation-families.md)

## Related techniques

- [Mining a backtest critique for reproducible failure tests](../corroboration/forum-test-mining.md)
- [Measuring how a published effect changes before the first possible fill](../corroboration/paper-trade-gaps.md)
- [Reconciling renamed hypotheses across independent research logs](../design/hypothesis-identity.md)
