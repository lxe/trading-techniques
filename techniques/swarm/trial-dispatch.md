# Handing a proposal to a backtest worker without losing its identity

A job needs two identifiers. The comparison key specifies what question is being answered. The attempt ID identifies one execution of that question. If a worker times out and another resumes, both attempts refer to one comparison.

## An example handoff

    mechanism     scale intraday size above a volatility cutoff
    signal        previous completed volatility close
    intervention  linear ramp from 0 at 13.5 to 1 at 18
    control       full size above 13.5, zero below
    fixed         portfolio revision, feed snapshot, session calendar
    grid          each financing model × cost tier × period
    rejection     increased drawdown outside the risk limit
    outputs       changed dates, orders, funding, returns, risk deltas

Include precise tie behavior at the cutoff, the actual risk limit, frozen hashes and date boundaries before dispatch. Make the queue reject unresolved fields. A short human label can be reused accidentally. If two proposals share that label but one buys pullbacks and the other scales breakouts, assign separate comparison keys and retain the alias history.

## Recovery after an interrupted batch

A worker claims the key with an expiring lease and places its output in an attempt-specific location. On completion, check the resolved inputs and expected row count before promoting the result. If a late worker returns the same result, retain one observation and two attempts. If the outputs differ, quarantine that comparison and compare the event traces. Completion order must never select the better score.

## Research value

1 + 2 + 1 + 0 — An immutable question and a separate attempt ID prevent retries and renamed proposals from inflating the search.

## Project evidence

- [A proposal changed identifiers between screening and full replay](../../cases/swarm-handoff.md)

## Related techniques

- [Reconciling renamed hypotheses across independent research logs](../design/hypothesis-identity.md)
- [Executing a complete candidate and cost matrix](../optimization/sweep-matrix.md)
- [Freezing a hypothesis before validation](../design/frozen-tests.md)
