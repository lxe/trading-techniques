# Industry leader returns and follower gaps

**Lead L090**

Price information may reach smaller companies after the largest companies in their sector.

## Proposed rule

At Wednesday close form dollar-volume-weighted five-day returns for each sector’s largest 30%. Rank liquid followers by that return minus half their own five-day return. At Thursday open buy the highest and short the lowest quintile with inverse-volatility weights and equal dollars per side.

## Comparison

Compare rankings based solely on leaders and solely on followers. Test whether collateral requirements displace other positions.

## Recorded result

The leader–follower gap scored −0.404 Sharpe at baseline costs and −1.022 at doubled costs. Using the leader alone scored −0.379 and −0.892. Turning over the book 69–77 times annually cost 272–509 basis points per year.

## Research value

1 + 1 + 1 + 1 — The leader-only ranking beat the follower adjustment, and both incurred several hundred basis points of annual costs.

## Project evidence

- [Separating industry leadership from follower reversal](../cases/study-industry-leader-diffusion.md)

## Related techniques

- [Separating industry leadership from follower reversal](../techniques/signals/industry-leader-diffusion.md)

## Sources

- [QuantConnect US ETF constituent history](https://www.quantconnect.com/docs/v2/writing-algorithms/datasets/quantconnect/us-etf-constituents)
- [QuantConnect Morningstar US fundamental data](https://www.quantconnect.com/docs/v2/writing-algorithms/datasets/morningstar/us-fundamental-data)
- [Industry Information Diffusion and the Lead-Lag Effect in Stock Returns](https://ideas.repec.org/a/oup/rfinst/v20y2007i4p1113-1138.html)
