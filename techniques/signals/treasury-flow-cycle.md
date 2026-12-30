# Separating early-month Treasury supply from month-end demand

This calendar strategy tests two distinct hypotheses about Treasury demand. One predicts selling pressure before a cluster of auctions. The other predicts purchases near month-end as bond portfolios adjust duration. Define the trading day of the month starting at one and remaining sessions ending at zero. Compute tomorrow’s intended sign using the exchange calendar. Short exposure applies to a prespecified early interval, long exposure to the last five sessions and zero elsewhere. Each interval should be evaluated alone before combining them.

## Orders for close-to-close returns

For illustration, use sessions three through seven for the short and the last five for the long. Count actual exchange sessions on the schedule known before submitting each order. If tomorrow’s one-based session number is i and there are N sessions in the month, the long interval requires N − i between zero and four inclusive. Choose cash if the windows overlap.

Trade the transition at the preceding session’s close using instructions submitted before its closing auction cutoff. A decision using the final closing price cannot also rely on that fill. Size from the last available pre-auction marks and record slippage relative to those marks.

## A month with twenty-one sessions

For a month containing twenty-one trading sessions, an early short covering sessions three through seven requires a position established before the third session’s return begins. A late long covering sessions seventeen through twenty-one must similarly exist before session seventeen. In a 60/40 mix of long- and intermediate-duration funds with a 35% portfolio budget, the early targets are −21% and −14%. The signs reverse in the late window. Charge borrow only on the short balances and account for the return on idle cash between windows.

In this example, sell short at the close of session two, cover at the close of session seven, buy at the close of session sixteen and return to cash at the close of session twenty-one. The last order relies on the next month starting outside the short window.

A day-of-month rule is only a proxy for auctions. Holidays, refunding schedules and exceptional issuance can change the alignment. Equal time spent long and short cannot guarantee zero duration exposure, because volatility and yields can differ across the two intervals.

Test calendar windows shifted one session each way. Compare a schedule built from contemporaneously announced auctions with the fixed calendar. Estimate bond sensitivity for each leg and the combined portfolio, and compare fund returns with a properly rolled futures implementation after contract rounding.

## Research value

1 + 1 + 1 + 1 — The hypothesis depends on specific cash-flow series and their release times.

## Project evidence

- [Separating early-month Treasury supply from month-end demand](../../cases/study-treasury-flow-cycle.md)

## Related techniques

- [Defining event windows in exchange sessions](../signals/session-calendar.md)
- [Tracing repeated use of a risk multiplier](../portfolio/risk-stacking.md)
