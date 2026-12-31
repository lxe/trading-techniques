# Missing partial fills and terminal orders after restart

**regression**

A reported passing suite dropped the callback for a 40-unit purchase on a 100-unit order. Both a subsequent cancellation and an open partial ticket had to leave all 40 protected against resale. A separate restart recovered a completed 100-unit ticket despite an empty open-order list. All 100 were protected on the fill date and none remained newly restricted on the next settlement date. Replaying the first 40 before a final 60 had to leave 100 restricted rather than 140. The fixtures assume retained broker ticket history.
