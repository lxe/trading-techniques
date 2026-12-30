# Intraday allocation and reversal controls

**Lead L058**

Simultaneous index entries can compete for capacity, while direct reversals amplify trading costs.

## Proposed rule

When SPY and QQQ requests exceed remaining exposure, scale both proportionally or give QQQ priority. At half-hour checkpoints track the best price since entry and tighten stops after favorable moves of 1, 1.5 or 2 volatility units.

## Comparison

Test exiting to flat before reversing, a one-entry limit and a buffered VWAP exit. Repeat under one-minute delays and doubled costs.

## Evidence limitation

The pure volume-weighted average price exit was rejected in the earlier intraday configuration. That result predates later changes to gap filters, trading hours and volatility requirements.

## Research value

2 + 2 + 1 + 0 — Testing which simultaneous entry gets capacity is useful, but the older exit rejection cannot settle the allocation question.
