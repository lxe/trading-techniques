# Trading research techniques

A library of techniques for researching trading strategies, building simulators, and running backtests. We collected these notes while working on AlphaMirrorRunner and Quant Fast Lab. They cover what worked, what failed, and the bugs we found along the way.

**[Browse the library →](https://trading-techniques.lxe.co/)**

## Explore the library

- [Techniques](techniques/) — market data, simulation, order execution, accounting, and performance.
- [Research leads](leads/) — strategy ideas, how they were tested, and what happened.
- [Cases](cases/) — individual experiments, bugs, and fixes.
- [Sources](sources/ledger.jsonl) — papers, datasets, code, and public discussions.
- [Guides](guides/) — how to [build a simulator](guides/simulator.md), [debug a backtest](guides/pitfalls.md), or [compare strategy variants](guides/strategy-families.md).

## Use with agents

Search the Markdown files in a clone or query the [public API](browser/README.md).

```sh
curl -G 'https://trading-techniques.lxe.co/api/techniques' \
  --data-urlencode 'q=partial fills' \
  --data-urlencode 'category=execution'
```

Use the returned ID to read a [full technique](https://trading-techniques.lxe.co/api/techniques/partial-fills).

## Run locally

Build the offline browser with Python 3.11 or later.

```sh
python3 browser/build.py
```

Open `browser/dist/index.html` to browse offline. To run the API as well, start `python3 browser/api.py` and open `http://localhost:4175`.

[Contribution guide](AGENTS.md) · [CC0 1.0 Universal](LICENSE) · [Third-party notices](NOTICE.md)
