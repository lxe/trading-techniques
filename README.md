# Trading research techniques

A library of methods for building trading simulators, designing experiments and diagnosing failed backtests. The examples draw on AlphaMirrorRunner, Quant Fast Lab and work on Python and Zig simulators for QuantConnect LEAN.

Start with a [first replay](guides/simulator.md), [audit fixes](guides/bugs.md), [performance and data mirroring](guides/implementation.md) or [experiment design](guides/optimizer.md).

[Techniques](techniques/) explain how to implement a method. [Cases](cases/) document what happened in specific tests. [Research leads](leads/) describe hypotheses, comparisons and results where available. The [scoring guide](guides/scoring.md) explains the rankings.

## Offline browser

Read the Markdown directly or build a searchable copy with Python 3.11 or newer.

```sh
python3 browser/build.py
```

Open `browser/dist/index.html`. Search and filtering run locally.

[Guides](guides/) · [Source ledger](sources/ledger.jsonl) · [Contribute](AGENTS.md)

Original writing and code are dedicated under [CC0 1.0 Universal](LICENSE). See [third-party notices](NOTICE.md).
