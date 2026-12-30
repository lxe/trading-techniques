# Treasury carry and curve roll-down

**Lead L010**

Different maturities may earn different returns from yield spreads and aging along an unchanged curve.

## Proposed rule

For 2-, 5-, 10- and 30-year yields subtract the three-month yield and add duration times the local slope versus 1, 3, 7 and 20 years respectively. Smooth over 21 days. Trade after month-end using inverse volatility and signals clipped at ±1.5 percentage points.

## Comparison

Compare long-only exposure with a duration-neutral high-minus-low carry-per-volatility spread after costs across four periods.

## Recorded result

Over 2005–2026 at two basis points per side, the futures versions scored −0.20, −0.23 and −0.99 Sharpe. The long-only fund version reached 0.26 but lost money in both 2020–2023 and 2024–2026.

## Research value

1 + 2 + 1 + 1 — The long-only fund looked better than the futures variants but lost in both recent periods.

## Sources

- [Carry](https://www.nber.org/papers/w19325)
- [Carry](https://ideas.repec.org/a/eee/jfinec/v127y2018i2p197-225.html)
- Yield Curve Premia · `src-c1be03ff0c79`
