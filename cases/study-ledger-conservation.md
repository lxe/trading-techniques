# Testing portfolio conservation independently of the execution engine

**regression**

The simulator’s differential fuzz suite defines 500 random account trials of 12 steps, with dividend events at steps four and nine. It checks the final conservation identity and, when the native library is available, compares fills, fees, cash and equity after trades. The independent identity is useful even without the native backend.
