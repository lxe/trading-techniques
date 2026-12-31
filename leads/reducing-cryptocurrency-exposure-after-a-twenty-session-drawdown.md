# Reducing cryptocurrency exposure after a twenty-session drawdown

**Lead W111D**

A drawdown rule that helps an intraday equity strategy could have a different effect on a slower cryptocurrency position that already has a trend exit.

## Proposed rule

Measure the decline from a trailing twenty-session high using completed prices. Reduce the cryptocurrency allocation as the decline deepens. Fix the reference series, exposure floor and response curve before running the comparison. The recorded screen specifies the horizon but omits those settings.

## Comparison

Keep the original trend conditions and bitcoin to ether weights fixed. Compare the unchanged allocation with both the reduction and a reversed response. Remove 2020 separately to check whether one crash accounts for the difference.

## Recorded result

In the 2008–2024 study, development Sharpe at double costs fell by 0.050 to 0.055 across four portfolio models. The reported comparison excluding 2020 lost 0.071. Reversing the signal yielded changes between −0.007 and +0.002.

## Research value

1 + 2 + 1 + 1 — The loss persisted without the crash year, while reversing the sign left no useful gain.

## Related techniques

- [Tracing repeated use of a risk multiplier](../techniques/portfolio/risk-stacking.md)

## Related leads

- [Equity correlation stress applied to crypto](equity-correlation-stress-applied-to-crypto.md)
- [Scaling Nasdaq breakouts with the prior twenty-session drawdown](scaling-nasdaq-breakouts-with-the-prior-twenty-session-drawdown.md)
- [Tilting Bitcoin exposure with the ether exchange ratio](tilting-bitcoin-exposure-with-the-ether-exchange-ratio.md)
