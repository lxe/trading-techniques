# Two-venue best prices and tied sizes

**implemented**

The quote builder checked positive prices and sizes, took the highest bid and lowest valid ask and added size only where a venue matched the chosen side. It invalidated locked and crossed pairs. The execution adapter tracked older observations for age checks while requiring a two-sided market at the fill boundary.
