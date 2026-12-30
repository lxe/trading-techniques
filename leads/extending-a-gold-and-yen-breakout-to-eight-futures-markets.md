# Extending a gold and yen breakout to eight futures markets

**Lead L030**

Would adding six markets improve the risk-adjusted return of a breakout strategy? The original pair traded gold and Japanese yen. The expansion added silver, copper, crude oil, euro, Australian dollar and ten-year US Treasury note futures.

## Proposed rule

Go long after a close above the highest high of the preceding 40 sessions. Go short below the lowest low. Require 10-day average true range (ATR) to be at least 90% of 60-day ATR. Place the initial stop 1.5 times the 20-day ATR from entry. A Chandelier exit trails the best price by two ATRs, below the peak for a long and above the trough for a short. Split risk equally across active contracts and target 10% annualized portfolio volatility.

## Comparison

Keep the rule fixed and vary only the set of contracts. Compare Sharpe ratios after two basis points of trading costs. Inspect each subperiod so one market or crisis cannot conceal a weak result elsewhere.

## Recorded result

The 2005–2026 comparison rejected the expansion. Sharpe was 0.303 for two contracts, 0.254 for four, 0.168 for seven and 0.258 for eight. The eight-contract version scored −0.05 in 2015–2019 and 0.00 in 2020–2023. The earlier two-contract study used a different comparison. Use the two-contract result from this rerun as the baseline.

## Research value

1 + 3 + 1 + 1 — Rerunning the original pair under identical settings supplies a valid baseline for all three expansions that underperformed it.

## Related techniques

- [Comparing trailing exits with fixed payoff targets on channel breaks](../techniques/signals/channel-chandelier.md)

## Related leads

- [Gold and yen breakouts during carry unwinds](gold-and-yen-breakouts-during-carry-unwinds.md)
