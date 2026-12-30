# Distinguishing revised requests from converted quantities

**regression**

An earlier routine multiplied both past fills and the target holding by the ratio of revised to previous order size. Its successor queries the broker’s cumulative fill after a quantity change. The regression fixture increases a sale from 100 to 150 after 40 filled, expects 110 remaining and checks that no second sale is submitted. A separate conversion fixture supplies a new total of 50 and 20 filled, leaving 30. The revised lookup catches ticket errors without forcing reconciliation, so missing or stale ticket data remains outside the demonstrated cases.
