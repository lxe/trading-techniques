# Using opening quantity to classify same-session resales

**regression**

The fill auditor saves opening inventory and accumulates each session’s purchases and sales by symbol. Its counter increments on a sale after purchases when cumulative sales exceed opening inventory. A fixture starts with 100 units, buys 20 and sells ten, expecting zero qualifying sales. An additional sale of 95 raises the expected count to one. Other fixtures require rejection of a small overdraft and a fractional short. The counter measures affected sale records. Grouping by order and reporting quantities are additional diagnostics.
