# Specializing attribute reads inside compiled strategy callbacks

**implemented**

The compiler installed a per-site fast path for type-version-guarded attribute reads, including object slots, doubles, date fields and selected getters. The runtime report lists 1.11 seconds of market callbacks versus 1.85 seconds interpreted for a 12-year configuration with 14,587 orders. Compilation also changed dictionary operations and transformed Python syntax. The report does not isolate the time saved by any one transformation.
