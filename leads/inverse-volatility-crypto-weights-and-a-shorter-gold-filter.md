# Inverse-volatility crypto weights and a shorter gold filter

**Lead L172**

A dynamic split may reduce concentration when Bitcoin and ether have unequal risk.

## Proposed rule

Once ether has 101 observations, replace the fixed 65/35 allocation multipliers with normalized reciprocals of each asset’s 20-day annualized volatility floored at 22%. Separately test allocating reserves to gold above its 50- and 100-day averages instead of 50 and 150 days.

## Comparison

Compare each modification independently with unchanged trend signals at standard, doubled and tripled costs.

## Recorded result

Inverse-volatility weights reduced 2015–2024 portfolio Sharpe from 2.681 to 2.654 and from 2.473 to 2.448 at double costs. Shortening the gold filter separately had little effect at 2.680 and 2.474 respectively.

## Research value

0 + 1 + 0 + 1 — Independent tests separate volatility weighting from shortening the gold trend window.

Reproducibility 1/2 — The project’s 2015–2024 development runs report these portfolio Sharpe ratios at ordinary, double and triple trading costs. Compare each row with the control in the same column. The daily returns are unavailable.

| Variant | 1× | 2× | 3× |
|---|---:|---:|---:|
| Unchanged portfolio | 2.6810 | 2.4729 | 2.2605 |
| Inverse volatility | 2.6539 | 2.4483 | 2.2386 |
| Gold, 50 and 100 days | 2.6797 | 2.4742 | 2.2640 |

## Related leads

- [Inverse-volatility allocation between Bitcoin and Ether](inverse-volatility-allocation-between-bitcoin-and-ether.md)
- [Volatility-managed bitcoin and ether trends](volatility-managed-bitcoin-and-ether-trends.md)
- [Requiring two gold trend signals](requiring-two-gold-trend-signals.md)
