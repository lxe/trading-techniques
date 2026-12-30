# Resuming metered data acquisition from an immutable raw cache

Resume a metered import without buying the same data twice. Track acquisition separately from conversion so that a change in adjustment policy or simulator schema can be handled offline using the original bytes.

## Inventory immutable partitions

Key a request by provider, dataset, schema, symbology convention, instrument, start-inclusive and end-exclusive times in UTC, and requested revision. Save the resolved provider revision and any delivery identifier with the response. A minute-trade product and a quote product require separate keys.

Write each transfer to a temporary file. Validate provider integrity metadata where available, record a local checksum and decode the file to check schema, requested instruments, bounds and expected gaps. Publish only after validation. A local digest detects later changes but cannot establish that an initially truncated download was complete.

## Reconcile before retrying

Suppose twelve instruments and three nonoverlapping years require 36 partitions. Thirty-one are valid, two transfers stopped and three partitions were never requested. Five need local work. The two interrupted requests might already have been billed. Check their existing delivery status, resume from a verified offset if supported or retrieve the completed delivery. Keep unresolved charges out of automatic retries.

Calculate any new request plan from uncovered intervals only. Bind the estimate, currency, expiry and approved spending limit to that exact plan. A stale estimate, changed request or exceeded limit must stop acquisition through an explicit runtime check. The estimate itself conveys no authorization.

## Offline conversion test

Key derived outputs by the input checksums and transformation version. Mock the provider, interrupt a transfer after acceptance, then restart and confirm that no duplicate purchase occurs. Change only the downstream normalization and require zero acquisition calls. Change the requested raw schema and require a fresh plan. Check row counts, duplicate keys and adjacent interval boundaries before publishing the merged history.

## Research value

0 + 2 + 0 + 0 — An explicit inventory catches missing partitions before workers reuse them.

## Project evidence

- [Resuming metered data acquisition from an immutable raw cache](../../cases/study-vendor-download-manifest.md)

## Related techniques

- [Checking which components ran during a stress window](../validation/stress-coverage.md)
- [Matching the effective strategy configuration](../design/resolved-baselines.md)
