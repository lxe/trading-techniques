# Dual-class share spreads after the next opening auction

**Lead W008**

Two share classes of one issuer offer a relative-price trade, but infrequent trading in one class can manufacture closing-price reversals.

## Proposed rule

Track paired classes such as GOOGL and GOOG or FOXA and FOX. Buy the relatively cheap share and sell its counterpart after a spread dislocation. Require both legs to meet a daily dollar-volume threshold and trade no earlier than the following open.

## Comparison

Compare closing marks with next-open fills and raise the liquidity floor from five to ten million dollars. Remove each pair in turn. Freeze the entry threshold because the reported summary omits it.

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
