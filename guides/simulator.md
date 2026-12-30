# Building a trading simulator one event at a time

Start with a replay small enough to calculate by hand. A useful first simulator reads one completed bar, submits one order, handles two partial executions and closes the position. Compare cash, shares and outstanding quantity after every event. Those intermediate states tell you where two implementations first disagree.

## Define the account and the rule

Use a fictional stock priced in dollars. Start with $2,000 cash and no holdings. Allow only whole shares, recognize cash immediately and charge $0.01 per share on each fill. Use the bid as the liquidation mark for this long position. This example omits taxes, interest and settlement restrictions.

The session opens at $100. At the first scheduled decision with an eligible one-minute close strictly above $101, target ten shares. Keep that target until the scheduled exit, then target zero. Hold no more than one working order. The $101 threshold is a fixed test input. A research version could estimate a [time-of-day breakout band](../techniques/signals/checkpoint-breakout.md) from earlier sessions.

Write down these [test conditions](../techniques/design/frozen-tests.md) before implementing the rule. Use integer cents for prices and fees.

## Replay the events in order

All times are exchange local. The bar labeled 09:30 covers 09:30 up to 09:31, closes at $101.05 and becomes available at 09:31:03. At equal times this fixture processes data arrivals before decisions. A newly accepted order can fill only on a subsequent quote. Assume the displayed size in this fixture is available to the order.

| Time | Event | Cash | Shares | Signed working remainder |
|---|---|---:|---:|---:|
| 09:31:02 | Decision before delivery. Skip the unavailable bar. | $2,000.00 | 0 | 0 |
| 09:31:03 | Bar arrives. Decision submits a buy for ten. | $2,000.00 | 0 | +10 |
| 09:31:04 | Buy four at the $101.10 ask. Pay $0.04. | $1,595.56 | 4 | +6 |
| 09:31:05 | Reevaluate the ten-share target. No new order. | $1,595.56 | 4 | +6 |
| 09:31:06 | Buy six at the $101.15 ask. Pay $0.06. | $988.60 | 10 | 0 |
| 09:31:07 | Mark at the $101.00 bid. Equity is $1,998.60. | $988.60 | 10 | 0 |
| 09:32:00 | Scheduled exit submits a sale of ten. | $988.60 | 10 | −10 |
| 09:32:01 | Sell ten at the $100.95 bid. Pay $0.10. | $1,998.00 | 0 | 0 |

The two buys cost $1,011.30 before fees. The sale returns $1,009.50 before fees. The $1.80 trading loss plus $0.20 in fees reconciles to the $2.00 fall in cash.

Run `python3 examples/shadow.py` to compare the replay with the hand-calculated account above. The script then removes fees, delays delivery and truncates the balance history in three separate tests. The first changed observation identifies a timing error, while an incorrect fee first appears in the fill stream.

## Implement the transitions

Store a queue of events ordered by time, priority and sequence. Keep observation time separate from [availability time](../techniques/data/history-boundary.md). Record order IDs and execution IDs separately because one order can produce several fills. In this fixture a buy has positive quantity and a sale has negative quantity.

```text
on decision:
    projected = shares + signed_working_remainder
    delta = target − projected
    if delta != 0 and no order is working and funding permits:
        submit delta and record its accepted remainder

on an unseen fill for the working order:
    require the fill has the order’s sign and fits its remainder
    cash_cents -= signed_quantity × price_cents + abs(signed_quantity)
    shares += signed_quantity
    signed_working_remainder -= signed_quantity
    record execution ID and close the order if remainder is zero
```

The fee term above is one cent times the absolute share count. Persist the fill ID and the ledger change together. At 09:31:05 the account already projects four held plus six working. Subtracting only the four held shares would request an extra six. See [partial fills](../techniques/execution/partial-fills.md), [projected holdings](../techniques/execution/projected-holdings.md) and [cash funding](../techniques/portfolio/cash-funding.md).

## Turn the replay into a regression test

- **Delivery delay.** Move the bar arrival to 09:31:04. The 09:31:03 decision must produce no order. Keep the original decision schedule.
- **Future quote change.** Raise only the second ask by $0.10. The original order remains ten shares. With the same fills, ending cash falls by $0.60. This checks [decision causality](../techniques/simulation/fill-perturbation.md).
- **Restart.** Save state after the first fill. Restore it and redeliver that execution ID. Cash and quantity must stay unchanged. The final account should match the uninterrupted replay. See [restart state](../techniques/simulation/restart-state.md).
- **Missing submission.** Suppress the first entry before acceptance. Expect no fill at 09:31:04. Record whether the next decision retries. See [outage injection](../techniques/validation/outage-injection.md).

Repeat the fixture with [broker events in different orders](../techniques/validation/broker-event-order.md). Before valuing the last position, verify that [the session closes exactly once](../techniques/validation/session-finalization.md). Rebuild balances from the fill list using an [independent ledger](../techniques/simulation/ledger-conservation.md). Once every row reconciles, compare an accelerated implementation with the reference [event by event](../techniques/simulation/differential-replay.md). Measure [preparation and replay times](../techniques/optimization/prepared-replay.md) separately so a faster summary path cannot conceal missing order records.
