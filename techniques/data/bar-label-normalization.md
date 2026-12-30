# Converting bar-start timestamps to a common completion clock

A simulator needs to know both which interval a bar summarizes and when the strategy could first have read it. Give equivalent bars the same interval key across feeds, even when one provider stamps the start and another stamps the end.

## Normalize each interval once

Keep the raw label, provider, label convention, source time zone and resolution. For a fixed-duration bar with trades in `[start, end)`, localize the raw label, resolve any daylight-saving ambiguity and convert it to UTC. Reject an ambiguous local time without an offset or other disambiguating information.

```text
end   = stamp + duration    if start-labeled, otherwise stamp
start = end − duration
ready = max(end, provider_release, receipt, processing_complete)
```

Use the actual interval length for shortened bars. Derive daily bar boundaries from the venue calendar. A daily label may be a session date rather than an instant. If only timestamps are available, specify an assumed delay from completion and label the readiness time as modeled.

Map the interval to the exchange session that contained it. A bar ending exactly at the session close belongs to that session. Key by instrument, session, resolution and UTC end. A normalized row already has an end timestamp, so a second pass must leave it unchanged.

## Boundary checks

For these one-minute fixtures, minute numbers count from local midnight.

| Start label | Equivalent end label | Minute number |
|---|---|---:|
| 09:30 | 09:31 | 571 |
| 15:59 | 16:00 | 960 |
| 12:59 on a 13:00 close | 13:00 | 780 |

Test both conventions across holidays, early closes and changes of UTC offset. Require identical keys and volumes. A bar delivered three seconds after 09:31 must be invisible at 09:31 even though its interval has finished.

## Research value

0 + 3 + 0 + 0 — A one-bar shift can expose the close of every bar before it exists.

## Project evidence

- [Converting bar-start timestamps to a common completion clock](../../cases/study-bar-label-normalization.md)

## Related techniques

- [Testing history queries at the decision clock](../data/history-boundary.md)
- [Testing that later prices cannot change submitted orders](../simulation/fill-perturbation.md)
