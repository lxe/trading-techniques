# Recovering cloud runs across capacity limits and delayed results

A backtest submission can fail before acceptance, succeed without returning a receipt, or finish before statistics are available. Persist the last confirmed state so a restart can distinguish those cases without launching another job.

## Submission journal

Before sending a request, record the build reference, canonical parameters, date range and a unique attempt label. Reuse the same idempotency key for recovery if the service supports one. Save the job reference atomically when acknowledged. A human-readable run name alone does not enforce uniqueness.

| Observation | Recovery |
|---|---|
| Explicit refusal for lack of capacity | Back off within a submission deadline, honoring the service's retry interval. |
| Invalid parameters or authorization error | Stop and retain the error. |
| Timeout after sending the request | Search accepted work for the exact attempt. Resume a unique match. Leave ambiguous cases unresolved. |
| Accepted job, temporarily unreadable status | Retry the status read against the same job. |

The distinction matters after a connection loss. An empty listing immediately after submission may reflect visibility delay. Without an idempotency guarantee or definitive rejection, blind resubmission risks duplicate compute.

## Completion and result collection

Poll for both errors and terminal success. A deadline stops local polling and leaves the remote state unknown. On a successful completion with missing statistics, start a separate result-collection budget. Fetch chart, logs, orders and summary independently, marking each artifact present, pending, unavailable or malformed. A missing order export and a verified zero-order run must remain distinguishable.

For a mock test, return a capacity refusal, accept the next attempt but lose its response, then expose that job through lookup. Return completion twice with empty statistics before serving a populated summary. Expect two create requests, one accepted job and one final summary. Repeat with statistics permanently absent and require an incomplete result that can resume collection without another create.

## Research value

2 + 2 + 1 + 0 — Distinguishing an unacknowledged launch from an explicit refusal prevents duplicate paid jobs.

## Project evidence

- [Separate submission and statistics polling](../../cases/cloud-remote-run-lifecycle.md)

## Related techniques

- [Binding a cloud build to the exact source bundle](../cloud/build-manifest.md)
- [Reassembling paged cloud logs without losing repeated events](../cloud/audit-log-pages.md)
- [Rebuilding rolling indicators and pending risk state](../simulation/restart-state.md)
