# Testing a holding period against its calendar anniversary

For a model that requires more than one calendar year before a gain changes category, compute an anniversary date for each disposed lot. A cutoff based on 365 elapsed days misclassifies some lots that span February 29.

Normalize the acquisition and disposal timestamps to accounting dates first. Use the lot’s effective holding start if the policy carries time from a prior position. Construct the same month and day in the following year. Define the February 29 boundary explicitly when that date does not exist in the following year.

```python
from datetime import date

def past_anniversary(start, sale):
    if sale < start:
        raise ValueError("sale precedes holding start")
    if (start.month, start.day) == (2, 29):
        boundary = date(start.year + 1, 2, 28)
    else:
        boundary = start.replace(year=start.year + 1)
    return sale > boundary
```

## Splitting a sale across the boundary

A synthetic lot of ten shares opens March 1, 2023 at $100. Sell five at $140 on March 1, 2024 and the other five at $140 on March 2. Exactly 366 days elapsed before the first sale. It still lands on the anniversary, so the model assigns $200 to each category. A greater-than-365 test would put all $400 in the later category.

Repeat for a January start that spans an ordinary year and for a February 29 acquisition. In this implementation February 28 is the next anniversary and March 1 is the first date beyond it. Test calendar boundaries independently of exchange session availability, then verify the dated fills used in an actual replay are valid sessions.

## Research value

1 + 2 + 0 + 1 — A fixed elapsed-day cutoff silently moves anniversary sales between categories when a leap day intervenes.

## Method reference

- [IRS Topic 409 on capital gains, losses and holding periods](https://www.irs.gov/taxtopics/tc409)

## Project evidence

- [One calendar year across a leap day](../../cases/study-calendar-anniversary.md)

## Related techniques

- [Tracking actual acquisition and inherited holding time separately](../tax/inherited-holding-period.md)
- [Replaying tax lot selection across accounting periods](../tax/lot-replay.md)
