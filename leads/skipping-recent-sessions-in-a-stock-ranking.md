# Skipping recent sessions in a stock ranking

**Lead L180D**

Recent reversals can contaminate a longer-horizon momentum score.

## Proposed rule

Omit the newest 0, 10, 15 or 21 sessions when ranking stocks. Keep stock eligibility, weighting and execution dates fixed.

## Comparison

Compare against the original skip convention on identical selection dates.

## Recorded result

All reported alternatives reduced development Sharpe, by 0.003–0.034.

## Research value

0 + 1 + 0 + 1 — Several skip lengths lose ground, with the original stock score and skip length left implicit.

## Related leads

- [Partial intraday size just above the volatility cutoff](partial-intraday-size-just-above-the-volatility-cutoff.md)
