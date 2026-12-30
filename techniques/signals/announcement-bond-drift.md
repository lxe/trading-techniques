# Directional bond drift following policy announcements

Post-announcement drift tests whether a bond fund keeps moving in the direction of its initial response to a scheduled event. Freeze the announcement calendar and separate monetary policy meetings from inflation releases. For a daily implementation, estimate volatility from the sixty sessions preceding the announcement. Require an event-day absolute return of at least half that daily standard deviation. Carry the sign of the observed return into a fixed future holding period and scale exposure to a predetermined volatility budget.

## A ten-session test with an opening fill

Use exchange-local dates for actual announcements, preserving the date known before entry. If the release follows the close, assign the first subsequent session as the response day. Define the event return from the previous close to the response close using comparable prices. Take the sample standard deviation of the preceding sixty daily simple returns. Skip missing or zero estimates. Set the signed weight to the sign of the response times the smaller of one and 0.08 divided by annualized volatility. Annualize by multiplying daily volatility by √252.

In this example, enter at the first tradable opening price after the response close. Exit at the close of the tenth session counting the entry session as one. Ignore a second event in the same series while holding. Charge spread and fees on both orders and borrow on any short.

Suppose daily volatility is 0.8% and the long-bond fund gains 0.6% on a meeting day. The hurdle is 0.4%. Annualized volatility is roughly 12.7%, so an 8% target permits approximately 63% exposure. If the signal uses the official close of 101 and the next available entry is 102, a later exit at 103 earns about 0.98% on the invested amount. A daily close-to-close calculation starting at 101 would include the preceding overnight gain.

## Isolating announcement effects

A full-day return mixes the reaction with information that arrived before the announcement. Further, a government yield series published after the close can require a longer decision delay than an exchange-traded price. The first return credited must match the executable entry for each input.

Shift the meeting calendar by fifteen sessions, take the opposite direction and compare with always buying after the original meetings. Remove dates overlapping month-end bond positions. Compare five, ten and fifteen sessions and repeat with the first overnight interval excluded.

## Research value

1 + 1 + 0 + 1 — A precise release clock separates pre-announcement exposure from a trade after the news.

## Method reference

- [Post-FOMC Announcement Drift in U.S. Bond Markets](https://ideas.repec.org/p/nbr/nberwo/25127.html)

## Project evidence

- [Directional bond drift following policy announcements](../../cases/study-announcement-bond-drift.md)

## Related techniques

- [Defining event windows in exchange sessions](../signals/session-calendar.md)
- [Testing history queries at the decision clock](../data/history-boundary.md)
