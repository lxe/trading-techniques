# A smaller compiled callback after moving rare attribute paths

**measured**

A compiler revision left common object and double member reads inline and moved other cases into a shared helper. Its attribute cache occupied 24 bytes on the measured build. The project recorded a primary module size change from 1,068 to 684 KiB, callback size from 318 to 163 KiB and cold compilation from 21.2 to 9.6 seconds. Twelve-year replay times ranged from 2.39–2.84 seconds before and 1.97–2.52 seconds after. The revision also changed dictionary operations, numerical helpers and compiler options. The ranges describe the bundle and do not isolate the effect of inlining.
