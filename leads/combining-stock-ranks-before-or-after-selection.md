# Combining stock ranks before or after selection

**Lead W051**

Blending scores before selecting stocks rewards broad agreement. Selecting each score’s leaders independently can concentrate the portfolio in names that perform poorly on the other measures.

## Proposed rule

Construct four ranks from capital returned to shareholders, short volume on rising days, filing earliness and low days to cover. Compare selecting the highest average ranks with selecting leaders separately for each input, allocating one quarter to each list and netting common names.

## Comparison

Keep the equity budget, hedge and execution clock fixed. Compare unique stock counts, effective concentration, turnover and performance after dropping each input.

## Recorded result

Separate selections reduced performance under both futures and inverse-fund hedges. The result applies to a long stock book with an index hedge and need not apply to paired long-short factor portfolios.

## Research value

3 + 3 + 2 + 1 — Changing the order of ranking and netting almost eliminated the benefit even though the factor inputs were unchanged.

Reproducibility 1/2 — These reported Sharpe ratios cover mid-2018 through 2024. Ranges reflect multiple separate-selection specifications.

| Hedge | Mix ranks first | Net separate lists |
| --- | --- | --- |
| Index futures | 0.97 | 0.03 to 0.15 |
| Inverse equity fund | 0.80 | 0.15 to 0.23 |

## Related techniques

- [Separate entry and retention ranks](../techniques/signals/rank-retention.md)

## Related leads

- [Residual momentum and defensive stocks under a shared index hedge](residual-momentum-and-defensive-stocks-under-a-shared-index-hedge.md)
- [Choosing an index hedge over individual stock shorts](choosing-an-index-hedge-over-individual-stock-shorts.md)

## Sources

- [Separate value and momentum portfolios versus composite ranking](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6255159)
- [FINRA short sale volume data catalog](https://www.finra.org/finra-data/browse-catalog/short-sale-volume-data)
- [FINRA equity short interest API](https://api.finra.org/data/group/otcMarket/name/equityShortInterest)
- [Quantpedia comparison of combined and separate value and momentum signals](https://quantpedia.com/dont-mix-what-should-be-separated-why-combining-value-and-momentum-signals-destroys-alpha/)
