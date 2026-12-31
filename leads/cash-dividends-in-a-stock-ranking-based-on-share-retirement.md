# Cash dividends in a stock ranking based on share retirement

**Lead C08**

Repurchases reduce the cash held by a company, but issuance can undo the reduction in shares. Dividends distribute cash without changing the share count. Combining the two may alter what the stock ranking selects.

## Proposed rule

Start with percentile ranks of repurchases divided by assets and the negative change in split-adjusted shares outstanding. Compare with including cash dividends over the same reporting period in the numerator of the first ratio. Use only information available at selection.

## Comparison

Also compare a separately ranked dividend measure at several weights. Keep the universe, market hedge and other inputs fixed. A weighted average of ranks is distinct from ranking a sum of dollar amounts.

## Recorded result

In the comparison through 2024, each reported dividend blend trailed the original four-input score. A dividend-only portfolio lost 2.08% annually and reached a 39.5% drawdown. The reported weight comparisons do not isolate the proposed sum of repurchases and dividends divided by assets.

## Research value

2 + 2 + 2 + 1 — The matched variants establish how a new dividend rank changed the selection while leaving the precise total-payout formulation open.

Reproducibility 1/2 — The figures compare the reported Sharpe of the original ranking with three dividend blends. Component-level stock ranks were unavailable.

| Dividend treatment | Sharpe |
| --- | --- |
| Original ranking | 0.974 |
| One-third weight | 0.544 |
| One-quarter weight | 0.602 |
| 10% of combined score | 0.538 |

## Related techniques

- [Auditing the first observable filing](../techniques/data/filing-time.md)

## Related leads

- [Repurchases and net share retirement in stock selection](repurchases-and-net-share-retirement-in-stock-selection.md)
- [Net payout yield within sectors](net-payout-yield-within-sectors.md)

## Sources

- Share issuance and subsequent equity returns in the 2008 Pontiff and Woodgate study · `src-5853353cc686`
