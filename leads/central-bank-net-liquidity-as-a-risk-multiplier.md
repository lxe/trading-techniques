# Central bank net liquidity as a risk multiplier

**Lead S5356**

Growth in central bank assets after accounting for government deposits and reverse repurchases might precede stronger demand for risky assets.

## Proposed rule

Subtract the Treasury General Account and reverse repurchase balance from Federal Reserve assets. Convert billions to millions before subtraction and align all three series to their publication times. Test changes against equity and crypto sizing independently.

## Comparison

Compare with a financial stress index and the copper-to-gold price ratio. Predefine the observation window and repeat without 2020.

## Recorded result

The net liquidity variants reduced portfolio Sharpe by 0.025 to 0.035 at double costs and changed sign in earlier history. The crypto variant gained only 0.0009 without 2020. The precise response curve was not preserved.

## Research value

1 + 1 + 1 + 1 — Unit conversion and publication timing are essential to interpreting a weak liquidity signal.

## Related techniques

- [Aligning a funding benchmark with the simulation calendar](../techniques/data/point-in-time-rate.md)

## Related leads

- [Credit and yield-curve warnings after publication delays](credit-and-yield-curve-warnings-after-publication-delays.md)

## Sources

- [New York Fed reverse repurchase agreement propositions API](https://markets.newyorkfed.org/api/rp/reverserepo/propositions/search.json)
