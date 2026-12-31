# Shared institutional ownership between stock pairs

**Lead P1165**

Two stocks can each have two institutional owners and share anywhere from zero to two of them. Testing whether common owners explain correlated selling requires the identities of the reporting managers for each security.

## Proposed rule

At each decision date, retain the manager, security, report period and publication timestamp for each available holdings report. For a given quarter, form the set of managers reporting each stock. One possible overlap measure divides the number reporting both stocks by the number reporting either. Leave it missing when neither set contains a manager.

## Comparison

Match pairs on industry, company size and total institutional ownership. Compare subsequent co-movement between high- and low-overlap pairs. Repeat after shuffling manager assignments within each quarter while preserving the number of holders per stock.

## Evidence limitation

The available holdings table had already aggregated the reports by security identifier. It omitted the manager key needed to reconstruct the intersection. The proposed comparison could not be measured with that table.

## Research value

2 + 2 + 1 + 0 — A security-level ownership count can pass a coverage check while losing the relationship the test needs. Check for the manager key before aggregating filings.

## Related techniques

- [Auditing the first observable filing](../techniques/data/filing-time.md)
- [Checking data eligibility before a simulation starts](../techniques/data/data-eligibility-matrix.md)

## Related leads

- [Institutional ownership changes after a filing delay](institutional-ownership-changes-after-a-filing-delay.md)
- [Residual correlation among the strongest momentum stocks](residual-correlation-among-the-strongest-momentum-stocks.md)

## Sources

- [SEC Form 13F institutional holdings dataset](https://huggingface.co/datasets/japan-opendata/us_sec_form13f_institutional_holdings_master)
- [SEC Form 13F holdings data archive](https://www.sec.gov/data-research/sec-markets-data/form-13f-data-sets)
- [Social links among fund managers and portfolio overlap](https://alphaarchitect.com/hidden-connections-fund-managers-facebook/)
