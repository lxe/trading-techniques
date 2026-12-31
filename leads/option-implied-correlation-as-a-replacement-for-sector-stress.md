# Option-implied correlation as a replacement for sector stress

**Lead S5298**

The relative price of near and distant implied correlation might warn of synchronized equity losses before realized correlation rises.

## Proposed rule

Test the one-month implied correlation index divided by its three-month or six-month equivalent. Include a change in the shorter ratio. Use completed observations before resizing equity exposure.

## Comparison

Compare with an unchanged brake based on realized correlations across nine sectors, using the same portfolios and cost multipliers.

## Recorded result

All four specifications hurt portfolio Sharpe at double costs through 2024. Losses ranged from 0.020 to 0.072 in a margin simulation and 0.013 to 0.070 in the cash simulation. Exact scaling thresholds were unspecified.

## Research value

1 + 2 + 1 + 1 — The forward-looking data added little against a realized-correlation control under either funding convention.

## Related techniques

- [Scaling exposure as sector correlations rise](../techniques/signals/correlation-brake.md)

## Related leads

- [Rising correlations among equity sectors](rising-correlations-among-equity-sectors.md)
- [Stock-level versus sector-level correlation stress](stock-level-versus-sector-level-correlation-stress.md)

## Sources

- Cboe S&P 500 Dispersion Index (DSPX) Methodology · `src-60e1e901583e`
- [Volatility surface calibration and implied correlation for index dispersion](https://github.com/Aaaaarin/vol-surface-dispersion)
