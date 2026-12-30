# Measuring currency drift across regional trading hours

A regional currency-flow test splits a single instrument’s trading day into locally meaningful windows. In one specification the euro futures position is short from 03:00 through 11:00 Eastern and long from 11:00 through 16:00. Hold no position during the remaining hours. Calculate each order from the latest completed bar before the session boundary. Store the exchange timestamp and the corresponding local time for each region to distinguish an absolute-clock hypothesis from a local-business-hours hypothesis.

## Clock and order convention

For illustration, use a contract quoted in US dollars per euro. A rise benefits a long euro position. Define boundaries in the America/New_York time zone, convert them to UTC separately for each date and record the corresponding Europe/London time. Choose the contract before the first order using the previous session’s liquidity and an expiry exclusion rule. Keep the same identifier through the last exit.

At each boundary, subtract the filled position and outstanding signed quantity from the new target. Use the first executable quote after the boundary. For a complete fill, charge the ask on a purchase and the bid on a sale. The gross gain on a completed leg is signed contract count × contract multiplier × (exit price − entry price).

## Position changes at the regional handoff

A short of two contracts must buy four to become long two at the handoff. With two contracts sold initially and two sold to flatten, the day involves eight one-way contract transactions. Charging the middle order as two instead of four understates trading costs by a quarter. If a liquidity outage prevents the reversal, the simulation must explicitly decide what happens to the outstanding short.

One failure policy cancels the new directional entry after a minute without a valid quote while leaving a reduce-only exit working. Confirm earlier orders are canceled before replacing them. Carry any unclosed quantity in the ledger and record the extra exposure until filled.

A continuous front-month series can select a thin serial expiry instead of the actively traded quarterly contract. Sparse prints can produce a stale price at exactly the desired boundary. European and US clock changes may occur on different dates, which can move a locally defined trade by an hour even if the nominal US time never changes.

List contract IDs and eligible quotes for every boundary. Test each direction separately and jointly under the actual bid and ask, then delay orders one minute. Report excluded sessions and distinguish unavailable trades from zero returns. Repeat with a smaller contract only after accounting for its own tick and commission.

## Research value

1 + 2 + 0 + 1 — Offset changes can place an entire currency session in the wrong interval.

## Method reference

- [Intraday Patterns in FX Returns and Order Flow](https://econpapers.repec.org/article/wlyjmoncb/v_3a45_3ay_3a2013_3ai_3a5_3ap_3a953-965.htm)

## Project evidence

- [Measuring currency drift across regional trading hours](../../cases/study-currency-session-segmentation.md)

## Related techniques

- [Keeping futures signals on identifiable contracts](../data/contract-identity.md)
- [Separating spread, slippage and borrow](../execution/cost-ladder.md)
