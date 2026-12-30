# Simulator causality and implementation equivalence

**regression**

The simulator suite perturbs a fill price by 2% and requires a changed fill with unchanged submitted quantities. Separate tests cover both time-span and count-based minute history, an index lag, native and Python execution, compilation fallback and random account ledgers. These are checks on the named paths. They do not establish equivalence for an arbitrary strategy or data set.
