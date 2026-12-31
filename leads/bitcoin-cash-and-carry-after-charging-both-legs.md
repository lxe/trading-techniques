# Bitcoin cash and carry after charging both legs

**Lead S6061**

The gap between spot Bitcoin and futures can pay for offsetting exposures only if the quote spread survives trading and roll costs.

## Proposed rule

When the futures premium exceeds 0.5%, buy spot exposure at 70% of capital and offset it with short Bitcoin futures of equal notional. Match rolls and verify distinct deliveries in a separate front-versus-deferred spread.

## Comparison

Compare static hedging with the threshold rule and triple the per-side cost. Distinguish historical spot from the shorter history of listed funds.

## Recorded result

Across the 2018–2024 screen the apparent cash-and-carry advantage reversed under higher costs. Calendar spreads had a separate drawdown of 43.4% and could not substitute for direct spot exposure.

## Research value

2 + 2 + 1 + 1 — A plausible premium filter failed when all required transactions became more expensive.

Reproducibility 1/2 — The reported Sharpe ratios compare the same premium condition at two cost assumptions. They cannot verify actual fill prices.

| Cost per side | Sharpe |
| --- | --- |
| 10 basis points | 0.60 |
| 30 basis points | −0.36 |

## Related techniques

- [Keeping futures signals on identifiable contracts](../techniques/data/contract-identity.md)

## Related leads

- [Perpetual funding as a spot crowding indicator](perpetual-funding-as-a-spot-crowding-indicator.md)
- [Equity futures financing spreads after removing persistent carry](equity-futures-financing-spreads-after-removing-persistent-carry.md)
