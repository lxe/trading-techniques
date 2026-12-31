# Temporary paths in generated audit code

**measured**

An earlier capture routine interpolated two temporary paths into the source and explicitly disabled compilation. The revision supplied those locations through process-local environment variables, restored previous values after each run and reused one transformation for compilation and execution. It also parallelized independent accounting runs. The change record lists two elapsed-time comparisons, 18.6 to 3.8 seconds and 47.1 to 5.8 seconds, and reports zero monetary difference at six decimal places. It covers three scripts without assigning each timing to a particular script. Neither comparison measures the path change alone.
