# Parallel accounting across 28 complete histories

**measured**

An account comparison already cached lot results but populated the cache serially. A revision dispatched 28 full lot and loss-matching replays to a process pool capped at 16 workers. The parent kept separate results for the standard and restricted trade histories. The recorded lot stage fell from 4.56 to 0.66 seconds, about 6.9 times faster. Total report time fell from 12.0 to 5.56 seconds, about 2.2 times faster. The report recorded zero monetary difference to six decimal places. The stage savings account for 3.90 seconds of the 6.44-second total difference, leaving 2.54 seconds unexplained by the stage timings.
