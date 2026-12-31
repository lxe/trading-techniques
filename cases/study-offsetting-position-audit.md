# A closing-position check with no minimum tape count

**implemented**

An inspected release check grouped signed fills by date and tested long index holdings against short index contracts and long inverse funds after processing each group. It reported the number of input tapes but accepted zero overlaps and zero excluded labels without requiring a positive tape count. With no matching tapes and no excluded labels in the summaries, that predicate would pass. The implementation also skipped sessions without fills. These are limitations of the check. The inspection did not establish that an actual release lacked tapes or contained an overlap.
