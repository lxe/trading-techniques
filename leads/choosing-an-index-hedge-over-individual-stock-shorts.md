# Choosing an index hedge over individual stock shorts

**Lead R978**

A stock ranking’s long and short sides may transfer differently when both compete with an existing portfolio.

## Proposed rule

Compare a funded 80% core and 20% stock allocation using 30 long leaders and an inverse index hedge with a separate long-short stock implementation. Net offsetting index exposures before trading and distinguish one- and two-session cash settlement.

## Comparison

Retain the unmodified core in each funding regime. Test both a funded long-short book and an additional half-size overlay. Separate the effect of the hedge from changes in gross exposure and financing.

## Recorded result

In 2025–2026 the funded long-and-inverse configuration improved the three constrained models. The half-size long-short overlay increased annual growth but reduced Sharpe from 2.027 to 1.944. The funded long-short comparison also lost 0.077 Sharpe.

## Research value

2 + 3 + 2 + 1 — Separate controls expose the weaker short-stock outcome without attributing an unmatched financing comparison entirely to hedge selection.

Reproducibility 1/2 — Reported later portfolio Sharpe uses the corresponding unchanged portfolio for each row. Funding models differ across rows.

| Model | Original | With stock strategy |
| --- | --- | --- |
| Cash, one-session settlement | 1.900 | 1.932 |
| Cash, two-session settlement | 1.900 | 1.933 |
| Limited margin | 2.024 | 2.046 |
| Long-short overlay | 2.027 | 1.944 |

## Related techniques

- [Measuring the funding cost of transferring a hedged strategy](../techniques/portfolio/hedge-funding-transfer.md)
- [Combining opposite index targets before routing the hedge](../techniques/portfolio/opposite-proxy-netting.md)
- [Testing a hedge under both gross and net exposure limits](../techniques/portfolio/paired-risk-limits.md)
- [Testing a new strategy in a shared account](../techniques/portfolio/marginal-contribution.md)

## Related leads

- [Stock count and hedge granularity in a small-cap replication](stock-count-and-hedge-granularity-in-a-small-cap-replication.md)
- [One annual loss-harvesting pass on a long-short portfolio](one-annual-loss-harvesting-pass-on-a-long-short-portfolio.md)
- [Combining stock ranks before or after selection](combining-stock-ranks-before-or-after-selection.md)
- [Quarterly timing risk in a hedged mid-cap stock portfolio](quarterly-timing-risk-in-a-hedged-mid-cap-stock-portfolio.md)
