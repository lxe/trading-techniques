# Comparing reserve assets under repeated cash withdrawals

A reserve asset may rank differently when held for a year and when sold repeatedly to finance other positions. Reconstruct the same requests for cash under each candidate and separate distribution income, changes in sale price and execution costs.

## Replay withdrawals on their original dates

Use a dated series of required deposits and withdrawals from the trading strategy. Freeze that series for the initial comparison. For each reserve candidate track tradable units, available cash, accrued but unpaid amounts, receipt dates and sale settlement. At every withdrawal record the amount delivered on time. A missed funding deadline is a failure even if the reserve’s total return is attractive.

For a synthetic illustration, compare a fund bought for $100 with a second bought for the same amount. Fund A pays $1 on day thirty. Fund B earns $0.90 over the same period. Suppose the simulator charges 10% on distributions and 30% on realized gains. For a buy-and-hold comparison with both payouts classified as distributions, A nets $0.90 and B nets $0.81.

Now require a day-twenty sale. Assume the two funds have accrued $0.70 and $0.60 in price appreciation and cost $0.15 and $0.02 per share to exit. Under this simplified model with costs charged separately after tax, their net increments are $0.34 and $0.40. The ordering reverses.

## Check the inputs behind a small difference

Use raw prices plus a dated distribution ledger or a consistent total-return series for the gross control. Counting distributions in both inflates yield. Preserve the publication date of each fund’s annual income breakdown. Run the earlier available breakdown and the final one as separate estimates. Finally allow funding shortfalls to change subsequent trades and measure the effect on the whole strategy.

## Research value

2 + 2 + 1 + 1 — Frequent withdrawals change realized income, exit costs and available cash enough to overturn a static yield comparison.

## Project evidence

- [Reserve rankings under scheduled withdrawals](../../cases/study-reserve-turnover.md)

## Related techniques

- [Isolating the value of liquid reserves](../portfolio/cash-funding.md)
- [Reconstructing ex-date distributions in a raw-price simulation](../data/raw-action-accounting.md)
- [Tracing settled funds through each purchase](../execution/settlement-replay.md)
