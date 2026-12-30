# Comparing arithmetic fixed-capital estimates with account replays

Use a fixed reference balance to compare the dollar pace of gains across periods. First calculate the arithmetic proxy from recorded returns. Then use a separate replay to find out whether the account could have executed those trades at that scale.

## Compute the proxy

Let B be the fixed reference capital, W₀ the initial account equity and r the series of net fractional returns with external deposits and withdrawals removed. For n sessions and A sessions per year, calculate

```text
proxy equity after n sessions = W₀ + B × sum(r)
annualized arithmetic dollars  = B × A × mean(r)
```

Keep valid flat sessions. Flag missing valuations before comparing periods. The second number is a rate of dollar gain at the reference scale. It is not a compounded annual growth rate.

For B and W₀ both equal to $100,000, +10% followed by −10% gives increments of +$10,000 and −$10,000. The proxy finishes flat. The compounded account ends at $99,000 because the second loss is $11,000.

## Replay the sizing decision

Replace the capital input to the sizing rule with B. Preserve actual holdings, settled cash, margin, prices, fees and existing orders. Check available buying power after lot rounding. Do not reset account equity each day. If reserve transfers are part of the experiment, record them as external flows.

For example, a 1% target at the reference balance permits one $1,000 share before costs, while a target based on $99,000 gives only $990. The replay can still reject the fixed-size order if buying power is insufficient.

Begin with fractional holdings and proportional costs. Introduce minimum fees and integer lots separately. Compare annualized dollar gains, skipped trades, peak cash requirements and recovery times. The proxy inherits the historical account’s trades and rescales even its fixed charges, which explains why it can diverge from the replay.

## Research value

2 + 2 + 1 + 1 — A fixed-base diagnostic can separate historical compounding effects from return quality.

## Method reference

- [Assessing a 960-trade backtest and its fill assumptions](https://www.reddit.com/r/algotrading/comments/1yk6c47/)
- [Comparing three months of live trades with a 13-year backtest](https://www.reddit.com/r/algotrading/comments/1yst70c/)

## Project evidence

- [Comparing arithmetic fixed-capital estimates with account replays](../../cases/study-constant-capital-proxy.md)

## Related techniques

- [Testing account size with discrete positions](../portfolio/scale-ladder.md)
- [Replaying lot selection across accounting periods](../tax/lot-replay.md)
