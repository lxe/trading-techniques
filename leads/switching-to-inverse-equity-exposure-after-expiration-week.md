# Switching to inverse equity exposure after expiration week

**Lead S5297**

The disappearance of monthly options positions might reverse a temporary lift in equity prices.

## Proposed rule

Use the week containing the third Friday for long SPY exposure. Hold SH, an inverse equity fund, the next week. Define holiday substitution before testing.

## Comparison

Isolate each leg, preserving costs and funding. Move both windows together as a calendar control.

## Recorded result

The two legs both lost in the development screen. Combining them did not rescue the trade.

## Research value

1 + 1 + 1 + 1 — Separating the legs identifies two losing windows behind the combined result.

Reproducibility 1/2 — The figures compare Sharpe at double costs in 2015–2024. The weekly returns are unavailable.

| Calendar trade | Sharpe |
| --- | --- |
| Expiration week SPY | −0.18 |
| Following week SH | −0.60 |
| Both | −0.55 |

## Related techniques

- [Defining event windows in exchange sessions](../techniques/signals/session-calendar.md)

## Related leads

- [Technology rebound after options expiration](technology-rebound-after-options-expiration.md)
- [Equity expiration-week unwind](equity-expiration-week-unwind.md)
- [Monthly options expiration and subsequent reversal](monthly-options-expiration-and-subsequent-reversal.md)
