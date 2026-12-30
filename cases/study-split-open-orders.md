# Rebasing open orders and cumulative fills across a split

**regression**

The execution regression uses this precise reverse-split order sequence and asserts that no extra sale is submitted. A separate raw-price factor parser in the local simulator rejects split changes it cannot model. These are distinct approaches to the same quantity-basis problem in order management and historical replay.
