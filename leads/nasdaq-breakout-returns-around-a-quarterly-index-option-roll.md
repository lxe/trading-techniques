# Nasdaq breakout returns around a quarterly index option roll

**Lead W036**

A recurring index option hedge may suppress large intraday moves before a quarterly roll and allow larger moves after it. Ordinary month-end trading could produce a similar pattern.

## Proposed rule

Keep the same QQQ breakout decisions and label the final three or five sessions of each quarter and the first five sessions of the next quarter. Measure entry frequency, net return per trade and the contribution of reversals separately in each window.

## Comparison

Compare equivalent boundaries in non-quarter months. Check 2014–2024 separately from 2008–2013, the proposed earlier control. Use actual roll dates where available to check whether the quarter-end calendar is an adequate proxy.

## Evidence limitation

A related test used calendar cutoffs, reducing or skipping entries from the 25th of quarter-end months and increasing size by 30% through the seventh day of the next quarter. Across 105 simulations the double-cost Sharpe change ranged from −0.033 to +0.004 in development and −0.085 to +0.004 in the earlier crisis period. These are portfolio sizing results. The proposed event-by-event reversal attribution remains unmeasured.

## Research value

2 + 2 + 1 + 0 — A change in portfolio exposure around a calendar date cannot establish whether individual breakout trades reversed at the close.

## Related techniques

- [Separating a signal from passive exposure](../techniques/design/matched-controls.md)

## Related leads

- [Index option gamma and intraday breakout profitability](index-option-gamma-and-intraday-breakout-profitability.md)
- [Leveraged sector flows and intraday breakouts](leveraged-sector-flows-and-intraday-breakouts.md)
