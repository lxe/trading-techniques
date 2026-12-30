# Conditional stock and bond rebalancing flow

**Lead L070**

A fixed-weight allocation can induce buying of underperformers before month-end and an unwind afterward.

## Proposed rule

At 15:55 Eastern with six sessions remaining, freeze each equity index’s month-to-date return minus its bond benchmark since the first close. Negate, divide by 4% and clip to ±1. Size by inverse 60-day volatility with a twofold cap. Exit with one session left or reverse until the next month’s first session.

## Comparison

Compare equity funds with futures and test whether contract rounding or the reversal drives results.

## Recorded result

At one basis point in 2005–2026, adding the first-session reversal to the month-end futures trade raised the standalone Sharpe ratio from 0.707 to 0.945. Maximum drawdown widened from 4.5% to 5.4%. Applying the signal in sessions six to ten instead produced −0.272.

## Research value

2 + 3 + 1 + 1 — A misplaced calendar window lost money while the first-session reversal raised Sharpe and widened drawdown.

## Sources

- Retail Financial Innovation and Stock Market Dynamics: The Case of Target Date Funds · `src-932076642aa0`
