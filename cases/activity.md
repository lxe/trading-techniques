# Missing intraday activity in historical stress

**invalid**

The constrained portfolio recorded 3,480 fills in 2008–2014. The order manager recorded zero intraday entries and zero exits. A coverage review found missing minute data. Other components could still generate fills. The same implementation recorded 10,089 portfolio fills, 849 intraday entries and 849 exits in the 2015–2026 comparison window.

After minute history was added, the revised implementation recorded 4,615 fills, 543 intraday entries and 543 exits in 2008–2014. The 2015–2026 counts remained 10,089, 849 and 849. Entries and exits count position transitions. One reversal can count as both, and an order can fill in several parts.

The revised run establishes participation. The implementation also changed, so the difference of 1,135 fills cannot be attributed to data alone. Neither the fill count nor the equal entry and exit counts prove complete coverage. In the daily-only control the same zero counters are expected by design.
