# Sector-relative low beta with explicit hedging

**Lead L091**

Low-beta stocks may outperform high-beta peers after matching their market sensitivity.

## Proposed rule

On monthly session ten estimate beta from 252-day market correlation times stock volatility divided by SPY volatility. Shrink 40% toward one. Within sectors of at least six names buy the lowest quintile and short the highest, rank-weighting each side. Scale each book inversely to its estimated beta with gross capped at 1.5 times capital.

## Comparison

Test realized market sensitivity, borrow availability and the effect of historical membership.

## Recorded result

The sector-neutral beta spread scored −0.484 Sharpe even before trading costs in the 2015–2024 development sample. Baseline costs lowered it to −0.662 and doubled costs to −0.905. Realized SPY beta remained −0.096.

## Research value

0 + 2 + 1 + 1 — Negative gross performance rules out costs as the sole failure, while realized market beta reveals incomplete hedging.

## Project evidence

- [Balancing market sensitivity across low- and high-beta stocks](../cases/study-sector-beta-spread.md)

## Related techniques

- [Balancing market sensitivity across low- and high-beta stocks](../techniques/portfolio/sector-beta-spread.md)

## Sources

- [QuantConnect US equities short availability data](https://www.quantconnect.com/docs/v2/writing-algorithms/datasets/quantconnect/us-equities-short-availability)
- [QuantConnect US ETF constituent history](https://www.quantconnect.com/docs/v2/writing-algorithms/datasets/quantconnect/us-etf-constituents)
- [Betting against beta](https://ideas.repec.org/a/eee/jfinec/v111y2014i1p1-25.html)
