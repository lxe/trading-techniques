# Trading research techniques

A historical stress test recorded 3,480 fills. The intraday strategy never traded. Its minute data was missing.

Other strategies kept trading through the 2008–2014 stress window. Only the [activity counters](cases/activity.md) exposed the gap. With minute data restored, the revised implementation recorded 543 intraday entries and 543 exits. The original run still tells us nothing about how that component would have handled the crisis.

[Browse the library](https://trading-techniques.lxe.co/)

## Start here

- [Execution bugs](guides/bugs.md) — See how a delayed acknowledgment can double a position. Run [15 repair exercises](examples/execution/README.md) or give a coding agent one defect with the regression tests withheld.
- [The optimizer experiment](guides/optimizer.md) — Genetic search won all eight comparisons. A positive-score cutoff would have discarded 1,697 of the 1,808 settings that improved growth across four configurations. [Check the arithmetic](examples/optimizer/check.py).
- [Diagnosing a suspicious backtest](guides/pitfalls.md) — Trace the first decision that depends on information the strategy could not have known. For a second opinion, [run a shadow simulator on the same feed](techniques/cloud/shadow-streams.md).
- [Strategy families](guides/strategy-families.md) — Follow six research questions across changes in sizing, funding, data and timing. See which conclusions survived later reviews.

## The library

[Techniques](techniques/) explain how to build and test a simulator. [Cases](cases/) record failures and reversals in AlphaMirrorRunner and Quant Fast Lab. [Research leads](leads/) preserve hypotheses, comparisons and negative results. The [source ledger](sources/ledger.jsonl) lists external material. [Research value](guides/scoring.md) and [reproducibility](guides/reproducibility.md) are scored separately.

Read the Markdown directly or build the searchable offline browser with Python 3.11 or newer.

```sh
python3 browser/build.py
```

Open `browser/dist/index.html`. The examples run with the Python standard library. The original market data and trading simulators are outside this distribution.

[Guides](guides/) · [Contribute](AGENTS.md) · [CC0 1.0 Universal](LICENSE) · [Third-party notices](NOTICE.md)
