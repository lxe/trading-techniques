# Batched daily and single-symbol minute requests

**implemented**

A mirror adapter batched daily history in groups of 30 symbols and requested up to 10,000 records per page. The daily adapter could fall back from consolidated data to a single venue after an HTTP error. The minute adapter requested one symbol at a time. Preserving the actual feed on every page is necessary to identify mixed histories.
