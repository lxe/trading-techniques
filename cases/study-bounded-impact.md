# Separating size impact, spread allowance and roll costs

**implemented**

The project’s NextQuoteImpactSlippageModel combines an asset-dependent floor, a 25 bp live half-spread cap, a 10 bp impact cap and a separate roll charge. Its equity fill code also crosses valid quotes. These are simulation assumptions rather than calibrated market impact estimates.
