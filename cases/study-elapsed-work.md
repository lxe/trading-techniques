# Reconstructing asynchronous job durations

**implemented**

The profiler linked background launches to later task checks, clipped activity to a reporting window and merged overlaps per worker. It also handled turns that ended while background work remained open. In some traces the next wakeup substitutes for an exit timestamp. The inferred category durations therefore carry timing uncertainty.
