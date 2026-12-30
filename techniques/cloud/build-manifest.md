# Binding a cloud build to the exact source bundle

A cloud backtest runs a compiled project. To reproduce it, identify every module that went into that build and the parameters passed when the job was created. The entry point alone cannot identify a strategy whose imported sizing or execution logic can change independently.

## Prepare the upload

Assemble a manifest of module names relative to the project root, encoded byte counts and SHA-256 digests. Hash the exact bytes produced after any newline or encoding conversion. Keep the dependency versions, engine version if exposed, language, entry point and intended parameter sets alongside the manifest. Exclude credentials and research outputs.

Start with an isolated project or compare the existing file list against the manifest. Update an existing module and create an absent one. If a write times out, read the remote file before choosing whether to retry. Resolve unexpected modules in a separate clean project when they might affect import resolution.

## Prove which bundle compiled

Where available, read back the uploaded contents and compare them with the manifest. Label a local-only digest as submitted source. Keep other writers out of the project between verification and compilation. Save the returned compilation reference immediately and poll that specific build.

| Compiler observation | Next action |
|---|---|
| Explicit success | Bind this build to the verified manifest and queue the parameter sets. |
| Compilation error | Save diagnostics with the manifest and withhold the batch. |
| Still pending at the deadline | Save the pending reference and resume polling later. |
| Source changed during compilation | Discard the association and compile from a clean snapshot. |

For example, two fee scenarios can share one successful compilation when fees are runtime parameters. Editing a helper to change fee rounding creates a new source bundle. Even an unchanged entry point must then refer to a fresh build.

Test the launcher with a mock compiler that stays pending for forty replies. No job should be created when the polling loop exhausts its budget. Then supply a success reply and verify that both scenarios reference exactly that compilation.

## Research value

0 + 2 + 0 + 0 — A stale helper module can invalidate a full batch even when the entry point matches.

## Project evidence

- [Frozen multi-file compilation](../../cases/cloud-build-manifest.md)

## Related techniques

- [Recovering cloud runs across capacity limits and delayed results](../cloud/remote-run-lifecycle.md)
- [Matching the effective strategy configuration](../design/resolved-baselines.md)
- [Isolating sibling imports between strategy variants](../simulation/strategy-import-isolation.md)
