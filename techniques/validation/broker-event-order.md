# Testing broker updates in different arrival orders

An execution test can keep the actual trades fixed while changing when the strategy learns about them. Model broker truth separately from each channel reporting it. This exposes duplicate liquidations, lost exits and incorrect ownership that synchronous fills cannot reproduce.

## A minimal broker fixture

Maintain an authoritative journal of executions, a client-visible order ticket, an open-order snapshot, a holdings snapshot and a callback queue. Each view has a sequence through which it is current. Advance the journal first, then expose that change through the other channels in different orders. A callback can occur while the submit call is still on the stack.

Start with 100 shares and accept one sell order for 100. Fill 40 shares. In each run deliver the cumulative ticket, the new holding of 60 and the 40-share execution report in a different order. Preserve the actual execution ID across deliveries.

```text
for sequence in permutations([ticket, holdings, report]):
    restore_fixture_before_delivery()
    for message in sequence:
        deliver(message)
        run_protective_check()
        run_scheduled_rebalance()
        assert_no_additional_sale()
    deliver(report)
    confirm_cancel_of_unfilled_60()
    reconcile_all_views()
    service_exit()
    assert_total_new_shares_offered_for_sale(60)
```

The six permutations exercise a single execution. Also reverse the two decision routines, restart after each delivery, suppress one callback permanently and repeat with a full fill. In the full-fill case a final replacement sale must be zero. Keep trade timestamps and prices identical across schedules.

## Detecting an inert implementation

A system that refuses all further orders passes the duplicate-sale assertions. Include a definite rejection of the original sale and require a subsequent attempt under the retry policy. Separately let the broker accept the original but withhold its ticket and visibility beyond the retry interval. The unresolved order must remain reserved until the broker provides authoritative evidence.

Log the first message after which submitted quantities differ, along with the strategy’s known holdings, pending shares and intent revision. Different arrival orders can legitimately change **when** an order becomes safe. The comparison concerns unauthorized exposure, lost instructions and eventual completion after reports converge.

## Research value

3 + 3 + 2 + 1 — Advancing tickets, holdings and callbacks independently reproduces a second liquidation that a broker mock with simultaneous updates would hide.

## Project evidence

- [Out-of-order fills and incomplete restoration](../../cases/callbacks.md)
- [Net positions and risk-reducing orders](../../cases/orders.md)

## Related techniques

- [Preventing duplicate orders during delayed callbacks](../execution/partial-fills.md)
- [Retrying rejected exits without duplicating orders](../execution/protective-retries.md)
- [Checking accelerated simulation against a reference](../simulation/differential-replay.md)
