# Independent mutations of price, leverage and signed quantity

**regression**

A reported passing regression held 50 units at 100 with leverage two, then moved the price to 120. Margin changed from 2,500 to 3,000, dropped to 1,500 at leverage four and rose to 6,000 when a second setter restored leverage one. A direct quantity change to −25 produced signed value −3,000, gross value 3,000 and margin 3,000. The native implementation computes all three totals in one scan and compares two generations before reuse. The test checks the answers without measuring the number of scans or the isolated speedup.
