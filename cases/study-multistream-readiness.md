# A stale deferred price despite a current completion date

**regression**

A reported passing regression set the front price and identifier one day behind the decision date and the deferred price twelve days behind. Although the completion marker was current, the seven-day age rule forced zero exposure. A second test raised an exception on the first history request and then supplied 30 dates for all three inputs. The first call returned zero, at least two reads occurred and the completion date advanced that day. The test checked recovery of the cache, without requiring a nonzero recovered signal.
