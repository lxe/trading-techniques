# Timing a prepared multi-session Zig loop

**measured**

The synthetic benchmark prepared 21 exchange-traded funds over 3,017 sessions. A separate run with order capture checked the order count, ending account value, cumulative fees and dividends against a Python implementation. The reported count was 5,982. The timed series disabled order capture and recorded a median of 2.70 ms inside the wrapper’s native-call timer, with 274.5 ms elapsed across 100 calls. The median excludes market preparation and order conversion. The benchmark uses fixed intraday checkpoints, a five-instrument core allocation and a 64-instrument storage limit.
