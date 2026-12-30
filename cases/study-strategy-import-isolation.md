# Isolating sibling imports between strategy variants

**regression**

The multi-file test in the local simulator creates two temporary projects containing the same module names and different 0.50 and 0.90 weights. It checks the logged constants and distinct ending equity. The loader evicts sibling names and restores temporary paths. The additional failure and process-isolation checks are proposed extensions.
