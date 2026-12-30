# Range and query limits in cloud log exports

**implemented**

One collector requested numbered ranges, accepted three response field names and bounded the number of log lines fetched. A second collector queried initialization, audit and annual summaries separately and removed equal strings. The two patterns motivate checking boundary semantics and event identity when constructing an exhaustive audit stream.
