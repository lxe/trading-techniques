# Stress-conditioned peer reversal

**Lead L089**

Temporary liquidity demand may cause stronger reversals within sectors when market volatility is elevated.

## Proposed rule

Subtract each sector’s mean five-session return from each stock’s return, requiring at least six peers. Buy the lowest 15% and short the highest 15% by inverse volatility. Refresh one of five staggered cohorts daily. Scale gross by prior VIX minus 14 divided by 16, bounded at 0.25–1.

## Comparison

Compare constant market-wide reversal and VIX ≥20 only. Exclude earnings windows only with dates known in advance.

## Recorded result

Weekly turnover reached 34 times capital. Annual costs of 175 basis points left a net Sharpe ratio of 0.028, while 323 basis points pushed it to −0.396. The volatility-conditioned ranking improved on a constant sector reversal rule but failed the net performance test.

## Research value

0 + 2 + 1 + 1 — The volatility gate improved sector reversal but left too little net return to withstand higher costs.

## Project evidence

- [Scaling within-industry reversal trades by market stress](../cases/study-industry-liquidity-reversal.md)

## Related techniques

- [Scaling within-industry reversal trades by market stress](../techniques/signals/industry-liquidity-reversal.md)

## Sources

- [QuantConnect US ETF constituent history](https://www.quantconnect.com/docs/v2/writing-algorithms/datasets/quantconnect/us-etf-constituents)
- [Evaporating Liquidity](https://ideas.repec.org/p/cpr/ceprdp/8775.html)
- [QuantConnect Morningstar US fundamental data](https://www.quantconnect.com/docs/v2/writing-algorithms/datasets/morningstar/us-fundamental-data)
- [Industries and Stock Return Reversals](https://ideas.repec.org/a/cup/jfinqa/v50y2015i1-2p89-117_00.html)
- [Evaporating Liquidity](https://ideas.repec.org/a/oup/rfinst/v25y2012i7p2005-2039.html)
