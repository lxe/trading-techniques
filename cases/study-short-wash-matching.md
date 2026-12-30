# Reducing adjusted short proceeds after a loss

**regression**

A synthetic short sale at 100 followed by a cover at 110 produces a loss of 1,000 across 100 units. The model matches a replacement short five days later, reducing its effective proceeds from 110 to 100. The final cover at 105 is expected to produce a combined recognized loss of 500. The implementation contains backward and forward matching paths. This particular fixture exercises the forward path.
