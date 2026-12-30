# Defining event windows in exchange sessions

An exchange-session calendar maps a research event to tradable opening and closing times. Construct the schedule as it was known at each decision. An unexpected closure announced tomorrow must not change the order the simulator submitted yesterday.

## Month-end offsets

Use one row per open session with its exchange-local date, time zone, scheduled open and scheduled close. Sort within each local month. With n known sessions in the month and a one-based position i, the offset is i − n. The final session has offset zero. Convert local timestamps to a common execution clock after computing any early-close adjustments.

Imagine a month ending on Sunday the 31st. Friday the 29th is a holiday and Thursday the 28th closes at 13:00. The final trading session is Thursday. The second session before month-end is Tuesday the 26th, assuming Wednesday and Tuesday are ordinary sessions. An entry at the opening of session −2 and an exit ten minutes before the final close mean buying Tuesday at the opening auction and selling Thursday at 12:50.

## Scheduled and observed announcements

Store when each schedule revision became known, the scheduled event time and the first observed publication time. A trade before an announcement uses the schedule available at submission. A trade using a released value must wait for publication and an executable market. If a meeting moves after an order has filled, retain the fill and apply the specified rescheduling policy prospectively.

Compare with windows shifted back a week. Match the elapsed trading minutes and early-close treatment where possible, recording unmatched cases. A full week compared with a holiday-shortened one can falsely attribute differences in time exposed to the event. Test an unscheduled closure and a release delayed beyond the close as separate fixtures.

## Research value

1 + 2 + 0 + 1 — A wrong session boundary can invalidate signals, orders and closing marks on the same day.

## Project evidence

- [Range position and the last trading sessions](../../cases/core.md)
- [Options expiration drift](../../cases/calendar.md)
- [Equity drift before scheduled announcements](../../cases/event.md)

## Related techniques

- [Separating a signal from passive exposure](../design/matched-controls.md)
- [Testing history queries at the decision clock](../data/history-boundary.md)
- [Estimating rebalancing pressure from portfolio drift](../signals/allocation-drift.md)
- [Directional bond drift following policy announcements](../signals/announcement-bond-drift.md)
- [Auction demand using dealer awards and bid coverage](../signals/auction-demand-surprise.md)
- [Testing Treasury returns after an auction clears](../signals/post-auction-relief.md)
- [Separating early-month Treasury supply from month-end demand](../signals/treasury-flow-cycle.md)
- [Monthly rebalance sensitivity to exchange session offsets](../validation/monthly-session-offsets.md)
