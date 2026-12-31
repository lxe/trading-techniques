# Year-end checks missed overlapping membership dates

**measured**

The reconstructed S&P MidCap 400 and S&P 500 histories shared 94 ticker strings at some point during 2019–2024. Treating both bounds as inclusive, 35 had intersecting calendar intervals. None intersected on December 31 of any of those six years. A boundary collision can reflect endpoint conventions, a symbol change or a reconstruction error. These counts describe input records, not duplicate holdings.

The mid-cap development run separately reported two excluded symbol-months. In the small-cap development run, the eligibility code excluded 56 symbol-months against the large-cap list and another 69 against the mid-cap list after removing large-cap matches. Those counts use the runs’ own histories, available symbols and rebalance dates. They cannot be reconstructed by counting raw overlaps.
