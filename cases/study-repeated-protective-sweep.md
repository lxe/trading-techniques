# Thirty unchanged checks followed by a small price move

**regression**

A cold-start fixture kept an indicator uninitialized while enforcing 25% and 15% group limits. After the first reduction it required zero additional fills across 30 unchanged ticks. It then raised a mark by 0.08% and required exposure at or below 15.0001% on the next check. The suite reported a pass. Counting fills alone would miss repeated submissions that never execute, so the stronger replay also counts requests and cancellations.
