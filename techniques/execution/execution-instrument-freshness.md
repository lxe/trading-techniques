# Checking the instrument being bought when another instrument supplies the signal

A signal computed from a liquid benchmark can arrive while the instrument selected for purchase has stopped updating. Perform a separate eligibility check on the selected instrument before sizing the entry, reserving cash or incrementing the session’s entry counter.

Resolve the execution instrument from the signal and account rules. Read its own trading status, price, last real observation time and data availability time. Normalize the timestamps to an agreed clock and determine the relevant trading session using that instrument’s calendar. A copied-forward bar must retain its original observation time.

For a same-session model with a 15-minute age limit, require all of the following.

- The instrument is eligible for trading and the price is finite and positive.
- A real observation belongs to the current session and was available by the decision.
- Its end time is no later than the decision, and its age is at most 15 minutes.

Reject the entry if the check fails and record the failed condition. If the model waits for a new observation, specify a signal expiry and rerun sizing and risk checks when it arrives. The fill model must separately establish an eligible execution quote. Keep any existing exit obligation active while waiting for valid data.

## Holding the signal constant

At 10:00 Monday a benchmark crosses its lower band, selecting an inverse instrument. Its displayed price of $35 comes from 15:59 Friday. An entry should be blocked. Supply a real Monday observation ending at 09:59 at the identical price. An otherwise eligible entry can now proceed.

Repeat with an observation aged exactly 15 minutes, another one second older, a future timestamp and a current bar copied from Friday. Verify that only the valid boundary case passes. Check that rejected attempts consume neither cash nor the finite entry allowance.

## Research value

2 + 2 + 1 + 1 — A current signal can mask a stale execution instrument and admit a purchase at an unusable sizing price.

Reproducibility 2/2 — Run `python3 examples/execution/benchmark.py demo` and inspect `proxy_entry`. It compares a defect and its repair on synthetic events.

## Project evidence

- [Changing only the timestamp of an inverse instrument](../../cases/study-execution-instrument-freshness.md)

## Related techniques

- [Selecting a fill reference for normal, locked and missing quotes](../execution/quote-side-reference.md)
- [Converting bar-start timestamps to a common completion clock](../data/bar-label-normalization.md)
- [Giving protective reductions priority over turnover rules](../execution/risk-cuts.md)
