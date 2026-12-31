# Empty allocation in a frequently evaluated portfolio blend

**measured**

The blend included the identity and size of an optional weight map. Its fallback changed from a newly created empty map to a shared empty object. The same patch also cached daily freshness checks and reduced repeated stock scans. Two reported single-core comparisons went from 5.63 to 4.13 seconds and 6.54 to 4.48 seconds with unchanged final account value and order counts. These endpoint checks alone cannot establish equality of all intervening orders.
