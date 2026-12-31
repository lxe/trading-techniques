# Trading delayed opening gaps across equities and defensive assets

**Lead S5343**

Trading after the first completed minute tests whether overnight moves survive a practicable entry delay.

## Proposed rule

Measure the opening gap relative to the previous close in TLT, IEF, GLD, SPY and QQQ. Follow or fade it from 09:31 to 15:55 Eastern. Freeze the minimum gap before testing.

## Comparison

Run both directions on the same dates under doubled costs. Compare earlier and later years and avoid using the opening price as the fill.

## Recorded result

All five fades lost in both periods. The strongest continuation result was barely positive in development.

## Research value

1 + 2 + 1 + 1 — A one-minute entry delay and five assets give little support for either simple interpretation of the gap.

Reproducibility 1/2 — The reported ranges span five funds. The later comparison uses doubled costs and does not reveal the ranking by instrument.

| Rule | 2008–2014 Sharpe | 2015–2024 Sharpe |
| --- | --- | --- |
| Fade | −1.39 to −0.45 | −2.10 to −0.88 |
| Follow | Unreported | −1.43 to 0.03 |

## Related techniques

- [Conditioning new entries on the overnight gap](../techniques/signals/gap-alignment.md)

## Related leads

- [Dollar-neutral reversal of dispersed opening gaps](dollar-neutral-reversal-of-dispersed-opening-gaps.md)
- [Extreme opening gap reversal](extreme-opening-gap-reversal.md)
