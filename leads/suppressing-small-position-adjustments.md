# Suppressing small position adjustments

**Lead L211**

A wider no-trade zone could reduce fees while allowing holdings to track their targets.

## Proposed rule

Compare separate tolerances for short covers and fund adjustments with a minimum order threshold of 0.5% and a tighter control.

## Comparison

Count avoided trades and measure drift from requested holdings in both development and stress windows.

## Recorded result

The wider fund tolerance reduced Sharpe by 0.012–0.017. The cover and minimum-order changes produced only −0.007 to 0.004. Tighter tolerances also hurt.

## Research value

0 + 1 + 1 + 1 — Both wider and tighter tolerances hurt, but several exact turnover thresholds are absent.

## Related techniques

- [Giving protective reductions priority over turnover rules](../techniques/execution/risk-cuts.md)

## Related leads

- [Minimum size for opening intraday positions](minimum-size-for-opening-intraday-positions.md)
- [Wider trading bands for risky holdings and cash sweeps](wider-trading-bands-for-risky-holdings-and-cash-sweeps.md)
