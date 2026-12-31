# Monthly options expiration and subsequent reversal

**Lead L102**

Dealer hedging around the third Friday may concentrate equity gains before expiration and unwind afterward.

## Proposed rule

Hold equal SPY and QQQ weights from the expiration week’s first open through expiration close, moving the third Friday to the previous session on a holiday. Separately trade opposite the sign of their mean weekly return from the next open to the third session’s close. Test long-only after negative weeks.

## Comparison

Compare non-expiration weeks, shift the calendar one week and remove the five most profitable months.

## Recorded result

Buying expiration week produced a 2015–2024 Sharpe ratio of −0.020 against 0.410 in other weeks. The long-only reversal scored 0.647, below the unconditional post-expiration long at 0.752, and fell to 0.251 after removing the five best months.

## Research value

0 + 2 + 1 + 1 — Removing five months and comparing unconditional longs separates expiration timing from ordinary equity exposure.

## Project evidence

- [Options expiration drift](../cases/calendar.md)

## Related techniques

- [Testing direction with inverted and delayed signals](../techniques/design/inverted-controls.md)
- [Separating a signal from passive exposure](../techniques/design/matched-controls.md)
- [Defining event windows in exchange sessions](../techniques/signals/session-calendar.md)
- [Testing that later prices cannot change submitted orders](../techniques/simulation/fill-perturbation.md)
- [Measuring dependence on a single crisis](../techniques/validation/event-concentration.md)
- [Paired block intervals for incremental performance](../techniques/validation/paired-bootstrap.md)

## Related leads

- [Technology rebound after options expiration](technology-rebound-after-options-expiration.md)
- [Equity expiration-week unwind](equity-expiration-week-unwind.md)
- [Switching to inverse equity exposure after expiration week](switching-to-inverse-equity-exposure-after-expiration-week.md)

## Sources

- [Stock price clustering on option expiration dates](https://ideas.repec.org/a/eee/jfinec/v78y2005i1p49-87.html)
