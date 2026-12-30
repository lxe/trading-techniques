# Comparing full and summary replay outputs

**implemented**

The compiled runner made a 12-field order buffer and a decision array optional. The kernel updated positions, cash and fees before conditional order storage and incremented the count regardless of logging. A regression test compared daily arrays with logging on and off. The search used suppressed logging, while the separate 9,216-setting timing sweep retained order arrays and checked their lengths against cumulative counts. That timing cannot quantify the benefit of suppressing the trace.
