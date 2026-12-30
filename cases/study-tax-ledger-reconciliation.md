# Checking mixed contract and fund gains by category

**regression**

Synthetic openings at 400 and 1,200 annualized basis points produce expected gains of $1,000 in the contract category and $1,500 in the short-term category. The test checks the category totals and corresponding instrument-group columns. A separate fixture compares group sums with reported totals across modeled alternatives. Another assertion checks that no reserved forward adjustment remains after its opening fill. These are internal accounting checks, independent of route feasibility.
