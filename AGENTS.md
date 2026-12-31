# Contributing to the trading research library

Search first. Extend a page when only a parameter or result changes. Write for readers who have never seen the original project. Keep private records, internal paths and personal details out of the repository.

- **Technique** — Add `techniques/<category>/<slug>.md`. Explain the procedure, when it fails and how to test it. Follow the [reference replay](techniques/simulation/differential-replay.md) footer for the [score](guides/scoring.md), evidence and related techniques. Put optional method references before the evidence.
- **Lead** — Add `leads/<dashed-title>.md`. Follow the [breakout example](leads/extending-a-gold-and-yen-breakout-to-eight-futures-markets.md). Give the hypothesis a unique, stable ID. Specify the rule, comparison and [score](guides/lead-scoring.md). For a recorded result, cite a relevant source, case, technique or related lead. Explain which comparisons the result supports. Omit empty sections.
- **Case** — Add `cases/<slug>.md` with a title, outcome label and observation. Include the comparison, units and limitations. Link it from a technique.
- **Source** — Append one record to `sources/ledger.jsonl` with a descriptive title and a unique `src-` ID followed by 12 lowercase hex digits. Reuse existing records for repeated URLs and Reddit threads. Keep mirrors in `alternate_urls` and retired IDs in `aliases`. Cross-link distinct revisions in both records’ `editions` lists.
- **Guide** — Add `guides/<slug>.md` with one title and links to the steps in a task.

For a checkable claim, add a paragraph under Research value following the [news example](techniques/corroboration/news-adapter-clock.md). Name the inputs, scope and [reproducibility rating](guides/reproducibility.md). Otherwise the rating defaults to zero. Keep contextual links separate from measured results.

Run any changed examples, then `python3 browser/build.py` and `python3 -m unittest discover -s browser`. Inspect `browser/dist/index.html`. The same build generates the [API catalog](browser/README.md). Commit the source files only.
