# An alternate fill history for a portfolio without a short hedge

**regression**

A synthetic fixture supplied one portfolio with a short hedge and a 25% annual return, and another without that hedge and a 20% return. The restricted row had to use the second history, show 20% pretax growth and omit the hedge contract pair. Its lot comparison replayed highest-basis-first and oldest-first matching on the same alternate fills. The implementation selects that branch only when an alternate capture is supplied. The test verifies routing under supplied inputs, without demonstrating that all portfolio sizes have independently simulated histories.
