# Testing repeated risk reductions before indicators warm up

A restarted strategy may have holdings and working orders before it has enough history to compute new targets. Run protective checks against the current portfolio during that interval. Test both repeated calls on unchanged state and the first small movement back through a limit.

## Replay sequence

1. Restore positions above a limit with at least one indicator unavailable. Record the current marks, cash, net asset value, open orders and fill count. Leave signal generation disabled.
2. Run the protective check, execute the required reduction and confirm that the final exposure sits just inside the permitted tolerance.
3. Advance the decision clock through 30 ticks while refreshing identical prices. Hold eligibility, settlement and trading hours constant. Require no further requests, cancellations or fills.
4. Change only the risky mark enough to cross the limit. Require a fresh reduction on that tick. Repeat with a pending reduction large enough to cure the breach. Count it once when planning further orders and retain the breach on the actual holdings report until it fills.

## Allowing for the denominator

In a synthetic account with 15,000 of the capped asset and 85,000 cash, a rise of 0.08% moves the numerator to 15,012 and total value to 100,012. The new weight is about 15.0102%, above a 15.0001% trigger. Choose a small enough lot to make a reduction possible.

A once-per-session flag can pass the unchanged sequence while missing the last step. A policy that trims on every cold tick fails the unchanged sequence even though each closing position is below the limit.

## Research value

2 + 3 + 1 + 1 — The unchanged sequence and one small price change distinguish duplicate suppression from a disabled safety check.

Reproducibility 1/2 — Compare the flat sequence with the single changed mark and recompute the weight in the example.

## Project evidence

- [Thirty unchanged checks followed by a small price move](../../cases/study-repeated-protective-sweep.md)

## Related techniques

- [Giving protective reductions priority over turnover rules](../execution/risk-cuts.md)
- [Retrying rejected exits without duplicating orders](../execution/protective-retries.md)
- [Rebuilding rolling indicators and pending risk state](../simulation/restart-state.md)
