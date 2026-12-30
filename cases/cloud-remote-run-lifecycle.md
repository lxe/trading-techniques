# Separate submission and statistics polling

**implemented**

One runner retried capacity and rate refusals at 15-second intervals, then polled a submitted job every ten seconds. It separately allowed eight reads for statistics, three seconds apart. Another runner checked for errors during execution and reread empty statistics after completion. Neither loop alone demonstrates safe replay of an ambiguous create request.
