# What readers can verify

Reproducibility rates the specific check supplied with a page. A runnable test of a timing rule can score 2/2 while the strategy’s performance remains unknown. Sort techniques or leads by reproducibility to find the checks first.

| Rating | Evidence available to the reader |
|---|---|
| 0/2 | The page describes a procedure or reports a result. No separate check accompanies it. |
| 1/2 | The page includes a comparison a reader can inspect, such as recorded control and variant values under several cost assumptions. |
| 2/2 | A command in the repository tests the stated behavior or reconstructs the stated calculation from supplied inputs. |

The [research value score](scoring.md) includes one point for a specific project measurement or regression. That point records what the researchers observed. A reported result can earn it even when the underlying observations are unavailable. Related techniques explain how to test a claim. Related leads and outside sources can motivate a test without verifying its outcome.

## Reading a lead

The recorded results come from project research notes. A lead ID identifies the hypothesis. A citation to a paper identifies a possible motivation, and a link to another experiment lets readers compare designs. Neither establishes the recorded return.

For example, the [midmonth adjustment](../leads/midmonth-risk-adjustments-for-monthly-stock-holdings.md) includes the portfolio Sharpe ratios from the development run summaries. At ordinary costs the adjustment gained 0.0008. At triple costs it lost 0.0105 relative to the unchanged portfolio. You can check those differences directly. Recomputing either Sharpe ratio would require the missing daily returns.

The [skew test](../leads/testing-lagged-option-skew-against-equity-returns.md) preserves a different kind of record. Its table transcribes the period comparisons reported in the screening notes. It reveals a sign change outside 2020, but the quotes needed to check the timing independently are unavailable.

## Checks to run

Run the commands from the repository root. The offline browser embeds the articles. The Python examples and CSV inputs ship with the repository.

- **Participation.** Run `python3 examples/coverage.py` to check the [stress-window counters](../techniques/validation/stress-coverage.md). The counts flag an inactive component. Identifying the data gap required a separate review.
- **Shadow accounting.** Run `python3 examples/shadow.py` to compare [four streams](../techniques/cloud/shadow-streams.md) with the expected events in the [simulator guide](simulator.md).
- **Execution.** Run `python3 examples/execution/benchmark.py demo` to compare fifteen defective routines with their repairs on synthetic events. The [execution guide](bugs.md) describes the failure mechanisms.
- **News.** Run `python3 examples/news_clock.py` to test a [late-crawl boundary](../techniques/corroboration/news-adapter-clock.md). Add `--verify-source` to fetch the two pinned files and check their contents against recorded hashes.
- **Selection.** Run `python3 examples/optimizer/check.py` to recompute the [optimizer comparisons](optimizer.md). The inputs preserve which proposals passed each screen. They cannot reproduce individual trading returns.

No score certifies a live deployment or an independent replay of the original trading strategy.
