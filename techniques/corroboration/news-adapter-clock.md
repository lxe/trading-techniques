# Auditing public source code for backdated news arrivals

Historical and live clients for the same news service can assign different times to the same story. Inspect the code that creates the historical timestamp and the code that releases an item to a live consumer. A common field name can hide different rules.

## Trace both readers at one revision

Pin the repository revision and record whether the deployed build is known to match it. Trace the raw publication and crawl fields through time-zone conversion, fallback branches, timestamp assignment, polling and deduplication. Include the handling of missing crawl times and late revisions. Save a small table of branch conditions and resulting event times.

In one public adapter revision, the historical converter could assign publication plus an hour when a crawl was more than a day late. Its live counterpart used crawl time. Consider a Monday 09:00 publication first crawled Wednesday at noon. A historical label of Monday 10:00 would expose the article at Tuesday's decision before collection.

## Test the discrepancy without placing orders

Run `python3 examples/news_clock.py`. At a crawl delay of exactly 24 hours, the labels agree. One second later, the historical label jumps back to publication plus one hour, placing it 23 hours and one second before collection. Add `--verify-source` to download the two pinned Tiingo files, verify both hashes and print the relevant C# lines. The Python example models timestamp assignment only. Live delivery also depends on the poll, symbol filters and duplicate handling.

Construct synthetic stories crawled just below, exactly at and just above the branch threshold. Include an edited article with the same identifier and a poll that returns two versions together. Record which version each path emits and when. Use distinct hashes of the actual model input because a provider may change text without changing the public URL.

At each cutoff, compare the complete eligible sets. Classify early arrivals, missing stories, extra stories, differing versions and symbol-mapping changes. A story is eligible for a strict delivery test only after the relevant version has arrived and scoring has completed on that path.

Avoid repairing the historical sample by deleting only the stories that hindsight shows the live reader missed. Use a rule observable by each reader at the time, or classify the historical study as dependent on unverified delivery. Recompute affected rolling scores after any exclusion. A single early story may influence many later decisions.

## Research value

3 + 3 + 2 + 0 — The historical converter could date a story before collection. Comparing its timestamp branches with live polling exposes a bias invisible in the published article time.

Reproducibility 2/2 — Run `python3 examples/news_clock.py` to compare synthetic stories at the pinned adapter’s 24-hour boundary. The deployed reader version is unknown.

## Method reference

- [Pinned historical news converter](https://github.com/QuantConnect/Lean.DataSource.Tiingo/blob/a6952abc44170b22211e337f2e02300af0faf775/DataProcessing/TiingoNewsConverter.cs)
- [Live reader at the same revision](https://github.com/QuantConnect/Lean.DataSource.Tiingo/blob/a6952abc44170b22211e337f2e02300af0faf775/DataQueueHandlers/TiingoNewsDataQueueHandler.cs)

## Project evidence

- [Different clocks in historical and live news adapters](../../cases/corroboration-news-adapter-clock.md)

## Related techniques

- [Adjudicating conflicting disclosure dates across public archives](../corroboration/disclosure-conflicts.md)
- [Testing history queries at the decision clock](../data/history-boundary.md)
- [Replaying missed entries and clustered data outages](../validation/outage-injection.md)
