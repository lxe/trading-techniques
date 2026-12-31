# Changing the eligible stock universe without changing the portfolio size

**Lead S5355**

The pool used to rank stocks can change a momentum strategy even when the portfolio still holds the same number of names.

## Proposed rule

Rebuild historical index membership including delistings. Restrict candidates to the largest 50, 75, 100, 150, 200 or 300 companies or admit the entire index. Apply the same residual trend ranking at each rebalance.

## Comparison

Match sample dates and costs. Separate the effect of more eligible names from changes in the number held and the retention threshold.

## Recorded result

Among 731 covered securities in 2016–2024, widening and narrowing both hurt relative to 100. Coverage was incomplete, so this result cannot establish a universal optimum.

## Research value

2 + 2 + 1 + 1 — Extending the historical universe reduced ranking performance despite greater breadth.

Reproducibility 1/2 — The table gives portfolio Sharpe changes relative to the top 100 at double costs. It cannot separate delisting effects from other changes in the stock pool.

| Eligible names | Sharpe change |
| --- | --- |
| 50 | −0.0454 |
| 75 | −0.0413 |
| 150 | −0.0457 |
| 200 | −0.0753 |
| 300 | −0.0915 |
| Entire available index | −0.1116 |

## Related techniques

- [Detecting index membership collisions between annual snapshots](../techniques/data/index-migrations.md)
- [Distinguishing an empty selection from missing data](../techniques/data/universe-quorum.md)

## Related leads

- [Smooth large-cap trends with a crash guard](smooth-large-cap-trends-with-a-crash-guard.md)
- [Residual correlation among the strongest momentum stocks](residual-correlation-among-the-strongest-momentum-stocks.md)

## Sources

- [Historical S&P 500 and Nasdaq-100 membership reconstruction scripts](https://github.com/thuningxu/sp500nq100)
