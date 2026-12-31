# Extending pension sizing to a second bond basket

**Lead L174**

The equity-versus-bond imbalance affecting long Treasuries could also affect an adjacent month-end duration allocation.

## Proposed rule

With one through five trading sessions remaining after today, scale the existing 21% long Treasury and 14% intermediate Treasury weights together. Multiply by 1.5 after month-to-date equity outperformance versus intermediate bonds and by 0.5 otherwise.

## Comparison

Compare static and reversed multipliers. Check total portfolio drawdown, turnover and validation across three cost levels.

## Recorded result

The 2015–2024 bond basket scored 0.768 Sharpe with pension sizing versus 0.618 before. The portfolio screen showed a much smaller difference, 2.726 versus 2.722. Further month-end tuning was frozen before independent validation.

## Research value

1 + 2 + 1 + 1 — Comparing the second bond basket with the full portfolio quantifies the dilution of a standalone timing gain.

Reproducibility 1/2 — The project’s 2015–2024 development runs report these portfolio Sharpe ratios at ordinary, double and triple trading costs. Compare each row with the control in the same column. The daily returns are unavailable.

| Variant | 1× | 2× | 3× |
|---|---:|---:|---:|
| Unchanged portfolio | 2.7215 | 2.5103 | 2.2924 |
| Two-level bond sizing | 2.7260 | 2.5137 | 2.2982 |
| Inverted rule | 2.7214 | 2.5122 | 2.2927 |

## Related leads

- [Relative pension demand for long Treasuries](relative-pension-demand-for-long-treasuries.md)
- [Blending monthly and quarterly pension rebalancing signals](blending-monthly-and-quarterly-pension-rebalancing-signals.md)

## Sources

- [Dash for Cash: Monthly Market Impact of Institutional Liquidity Needs](https://ideas.repec.org/a/oup/rfinst/v33y2020i1p75-111..html)
