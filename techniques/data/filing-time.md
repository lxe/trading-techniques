# Auditing the first observable filing

Reconstruct the financial statements a strategy could actually read at a historical ranking cutoff. Run the ingestion pipeline without orders and keep every revision. Replaying the latest vendor file can otherwise apply a corrected value to decisions made before the correction existed.

## Build a versioned record

Identify the issuer independently of its ticker. Key a fact by issuer, concept, reporting period, units and accounting scope. A quarterly flow and a year-to-date flow can share an end date, so retain period start and duration. Store filing ID, version, publication time, first receipt, successful parse time and value.

Use the latest of publication, receipt and completed processing as the earliest consumption time. Preserve time zones and the ordering of simultaneous events. If only a filing date exists, same-day availability is unknown. Either exclude the record from a strict intraday test or declare a modeled delay and stress it. A bulk download today cannot prove historical delivery.

At each cutoff, filter to eligible versions first. Resolve amendments and withdrawals within each fact key, then select the required reporting period. Track staleness from the period end and delay from publication separately. If the selected version withdrew a value, return missing instead of silently reverting to the old number.

## Regression fixture

Suppose a quarter ends March 31, the company files May 7 at 15:48 and the feed finishes ingesting it at 16:06 local time. A 15:55 ranking first sees the report on May 8, assuming a normal session. Operating profit is initially 12 million. A correction processed May 20 raises it to 17 million.

Append the correction and rerun May 9. The value must remain 12 million, with the same filing version and downstream rank. After the correction becomes eligible, verify that the selected version changes. Repeat with a late amendment for an older quarter to ensure it cannot displace a more recent reporting period.

## Research value

0 + 3 + 0 + 1 — Using the reporting period as the release time can move a signal months into the past.

## Project evidence

- [Filing receipt and earnings drift](../../cases/filings.md)

## Related techniques

- [Distinguishing an empty selection from missing data](../data/universe-quorum.md)
- [Testing history queries at the decision clock](../data/history-boundary.md)
- [Dealer Treasury inventory and settlement failures](../signals/dealer-inventory-congestion.md)
- [Hedging pressure and changes in speculative positioning](../signals/trader-positioning-pressure.md)
