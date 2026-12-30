# Merging sparse minute streams with scheduled callbacks

**implemented**

The Python fallback in the local simulator maintains per-stream cursors and updates the slice membership with bit masks. It calls on_data before scheduled callbacks on tied minutes. The corresponding runtime test exercises the C loop and Python fallback. That ordering is a local execution convention.
