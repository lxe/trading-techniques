# Recovery of inverse positions and intraday history

**regression**

The single-symbol recovery rule missed pending exits for an inverse ETF. A separate restart path lost historical absolute moves at each intraday checkpoint. The later release includes six restart cases for the inverse vehicle, an indicator round trip and a minute-history warmup test. The release reports passing tests. Source inspection here does not verify broker behavior.
