# Two ways to absorb a stock basket’s index hedge

**regression**

A long-only fixture allocated 20% to a stock-and-hedge component. Its checks prohibited simultaneous positive weights in the long and inverse index funds and any negative holding. The implementation returned twice the matched weight to the reserve. A second fixture combined a 10% long index contribution with a hedge sized at 25% of the basket beta and required a negative net index target with no individual stock shorts. The assertions cover target signs. They do not verify the exact reserve transfer or the sequence of fills.
