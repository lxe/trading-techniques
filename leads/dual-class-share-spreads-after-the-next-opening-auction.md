# Dual-class share spreads after the next opening auction

**Lead W008**

Two share classes of one issuer offer a relative-price trade, but infrequent trading in one class can manufacture closing-price reversals.

## Proposed rule

Track classes that were simultaneously listed, such as GOOGL and GOOG or FOXA and FOX. Standardize the log of the price ratio using a 20–60 session rolling mean and standard deviation. Enter at the following open if the absolute deviation exceeds 1.75 standard deviations and the gap to the mean exceeds four times the estimated round-trip cost of both legs in comparable return units. Buy the cheaper class and short equal dollars of its counterpart. Exit when the standardized gap crosses zero or widens beyond four standard deviations.

## Comparison

Compare closing marks with next-open fills and remove each pair in turn. Require both legs to pass the same trailing average dollar-volume floor. The proposal suggested $25 million to $50 million per day, while the recorded liquidity checks used $5 million and $10 million. The results cannot establish performance under the stricter proposal.

## Recorded result

The initial 2.69 Sharpe depended on an illiquid share class. The liquid next-open sample lost portfolio Sharpe and barely broke even alone under triple costs.

## Research value

2 + 3 + 2 + 1 — A single thin class and stale marks can make an apparent two-share arbitrage disappear when both legs must trade.

Reproducibility 1/2 — The liquid subset used a five-million-dollar floor. The first row also changes execution and coverage, so it cannot isolate latency.

| Sample | Standalone Sharpe |
| --- | --- |
| All pairs at closing marks | 2.69 |
| Liquid next open, double costs | 0.22 |
| Liquid next open, triple costs | 0.01 |

## Related techniques

- [Testing history queries at the decision clock](../techniques/data/history-boundary.md)

## Related leads

- [Pausing paired trades after spread instability](pausing-paired-trades-after-spread-instability.md)
