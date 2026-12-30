# Conditioning new entries on the overnight gap

An opening gap is the regular-session opening price divided by the comparable previous close, minus one. Use a consistent share basis, accounting for splits and the selected distribution convention. Wait until the opening print has arrived. Freeze the gap for the session so later prices cannot change the filter.

## Order intent

For a proposed increase in risk, set direction to +1 for long and −1 for short. If direction times gap is negative, suppress that increase. In this example zero is eligible and missing data blocks new exposure. Permit reductions and exits regardless of the result. Apply these tests to the proposed change in exposure, because a purchase may be closing a short.

Suppose a security closed at 80 and opens at 78.40. The gap is −2%. A positive breakout later in the morning proposes a new long position, so the direction times the gap is negative and the filter blocks it. If an existing short must be covered at the same time, the buy order that closes the short should proceed. Two buy orders can therefore have different outcomes even with identical prices.

A reversal makes this distinction visible. Starting short 100 shares, a target of long 60 implies a buy of 160. Split the order into a 100-share close and a proposed 60-share entry before evaluating the filter. With this negative gap, the resulting target is flat. Test the same fixture with a zero gap and a missing prior close. Under a strict negative-product rule, zero permits entry. Missing data requires a separate policy so an undefined comparison cannot silently pass.

## Measuring what the filter removed

An unadjusted split or distribution can manufacture a gap. Applying the entry filter to liquidation can trap an existing position. A standalone overnight continuation strategy has different timing and risk.

Compare aligned, opposite and unfiltered entries at the same checkpoints. Report gap size, excluded trades, costs and exposure. Check a flat gap, a split and an existing position that must exit against the gap.

Hold the position size for permitted entries fixed. Changing size on aligned entries as well would add a second hypothesis. Track the return of each suppressed trade on the same exit schedule, without allowing those hypothetical positions to consume simulated buying power.

## Research value

0 + 2 + 0 + 1 — Aligning the prior close and current open removes a common session error.

## Project evidence

- [Intraday bands and lagged volatility threshold](../../cases/breakout.md)
- [Overnight shock continuation](../../cases/overnight.md)

## Related techniques

- [Breakout bands by time of day](../signals/checkpoint-breakout.md)
- [Testing direction with inverted and delayed signals](../design/inverted-controls.md)
