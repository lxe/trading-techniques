# Execution bug repair benchmark

These 15 Python exercises reproduce failure mechanisms from the [execution review](../../guides/bugs.md) using small, synthetic broker events. Each exercise pairs a defective routine with a reference repair. The tests check intermediate quantities, permission decisions or account balances against hand-calculated answers. They run offline using the Python standard library.

## Run the demonstrations

Run these commands from the repository root with Python 3.10 or newer.

```sh
python3 examples/execution/benchmark.py demo
python3 -m unittest discover -s examples/execution -v
```

For example, the first exercise starts with 100 shares and submits a sale. An empty broker response arrives while the request is still unresolved. On the next check the broken routine sells another 100 shares. The repair reserves the original quantity until a definitive fill or rejection. Another test rejects the first sale and requires a fresh attempt, so disabling all retries fails.

## Give a coding agent one exercise

Create a new directory outside the repository. The packer refuses to overwrite an existing directory.

```sh
task_dir="$(mktemp -d)/exercise"
python3 examples/execution/benchmark.py pack invisible_exit "$task_dir"
python3 "$task_dir/sample.py"
```

The sample should fail initially. Give the agent access only to that directory. It contains a contract in `README.md`, one defective function in `candidate.py` and a visible example in `sample.py`. Use the same instruction and time budget across agents.

> Repair candidate.py according to README.md. Preserve the function signature. Run the sample and return only the repaired file.

After collecting the file, run the grader in a separate evaluator environment. Keep the test corpus and reference repairs unavailable to the agent during the attempt. The checks are public in this repository and held out only by the handoff procedure.

```sh
python3 examples/execution/benchmark.py grade invisible_exit "$task_dir/candidate.py"
```

The grader executes submitted Python. Review it first or use a disposable environment without credentials, network access or sensitive files. A temporary directory, isolated Python imports and a three-second timeout per input do **not** sandbox code.

Each input starts a fresh process. The grader sends only the function name and arguments, then checks the JSON result and detects input changes. It returns exit status 0 when every case passes and 1 on a failed repair. For a first-attempt comparison, count fully solved exercises out of 15. Record partial results separately and disclose retries or access to the solutions.

## Cases and invariants

| Exercise | What must remain true |
|---|---|
| `invisible_exit` | [Broker uncertainty](../../techniques/execution/broker-query-failure.md) preserves a reservation until a definitive outcome. |
| `fill_lag` | [Cumulative fill reports](../../techniques/execution/partial-fills.md) and lagging holdings describe each execution once. |
| `cash_release` | [Deferred purchases](../../techniques/execution/deferred-rebalance.md) spend only proceeds already credited. |
| `emergency_cap` | [Protective ceilings](../../techniques/execution/risk-cuts.md) can only reduce absolute exposure. |
| `owner_exit` | [Strategy ownership](../../techniques/execution/symbol-ownership.md) survives even when net holdings disappear. |
| `monthly_selection` | [Incomplete history](../../techniques/data/universe-quorum.md) leaves selection open for retry. A valid empty selection commits. |
| `retry_budget` | [Protective retries](../../techniques/execution/protective-retries.md) count distinct rejected attempts per instruction. |
| `gross_bound` | [Pending exposure](../../techniques/execution/pending-exposure.md) covers every independently executable subset of orders. |
| `split_rebase` | [Split notices](../../techniques/execution/split-open-orders.md) change all share quantities once per action. |
| `amendment` | [Order amendments](../../techniques/execution/amended-order-remainder.md) preserve executed quantity unless an authoritative fill update replaces it. |
| `proxy_entry` | [Proxy eligibility](../../techniques/execution/execution-instrument-freshness.md) requires current data for both instruments. |
| `risk_release` | [Risk protection](../../techniques/execution/risk-release.md) survives missing history and a saved zero limit. |
| `resale_limit` | [Resale restrictions](../../techniques/execution/durable-resale-restrictions.md) expire at the supplied settlement boundary. |
| `reversal` | [Short covers](../../techniques/execution/short-covers.md) and long liquidations reach zero before opening the opposite side. |
| `close_book` | [Closing balances](../../techniques/validation/session-finalization.md) reflect executions by the cutoff, including reports received later. |

## What the tests establish

`checks.py` contains 63 input and answer pairs. The first of each exercise is the sample, leaving 48 held-out checks. Compare `broken.py` with `repaired.py` after grading. The suite requires each defect to fail the sample and at least one additional input. It also checks the gross exposure calculation against exhaustive fill subsets on small examples.

The exercises isolate individual transitions on valid inputs. They do not reproduce the original source, the historical audit sequence, a live broker or a complete trading system. Their order, fee and settlement assumptions are local to each exercise. A passing repair establishes the specified behavior on the supplied traces. Full-system validation still needs independent event schedules and account reconciliation.
