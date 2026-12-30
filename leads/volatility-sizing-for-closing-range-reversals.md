# Volatility sizing for closing-range reversals

**Lead L178A**

A reversal near the bottom of a wide range can have more dollar risk than one in a quiet session.

## Proposed rule

Keep the entry rule based on the close’s location between low and high. Vary position size with recent volatility. Specify the lookback and cap before testing because the reported result omits them.

## Comparison

Match overall risk to the original rule and separate changes in trade size from changes in entry count.

## Recorded result

Development Sharpe changed by −0.001.

## Research value

0 + 1 + 0 + 1 — A nearly flat sizing result omits both the volatility horizon and the cap.

Reproducibility 1/2 — The project’s 2015–2024 development runs report these portfolio Sharpe ratios at ordinary, double and triple trading costs. Compare each row with the control in the same column. The daily returns are unavailable.

| Variant | 1× | 2× | 3× |
|---|---:|---:|---:|
| Unchanged portfolio | 2.7215 | 2.5103 | 2.2924 |
| Volatility sizing | 2.7202 | 2.5082 | 2.2928 |

## Related techniques

- [Filtering pullbacks by position within the daily range](../techniques/signals/range-position.md)

## Related leads

- [Volatility parity between dip trades](volatility-parity-between-dip-trades.md)
- [Capping individual equity dip positions](capping-individual-equity-dip-positions.md)
