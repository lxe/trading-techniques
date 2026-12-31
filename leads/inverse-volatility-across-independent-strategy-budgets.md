# Inverse volatility across independent strategy budgets

**Lead S5286**

A portfolio mixing macro timing, crypto and gold, and stock trends might benefit from matching their risk contributions.

## Proposed rule

Replace fixed 50%, 30% and 20% budgets with normalized inverse standalone volatility over 63 or 126 sessions. Keep intraday trading separate.

## Comparison

Try a static 55%, 25%, 20% split and report growth alongside volatility. Low correlation alone cannot establish which allocation earns its risk.

## Recorded result

The 2015–2024 margin simulations lost 0.045 to 0.072 portfolio Sharpe and 2.0 to 2.8 percentage points of annual growth under dynamic weighting. Cash simulations lost 0.066 to 0.100 Sharpe. In a later monthly retest across four account models, annual growth fell 1.98 to 4.42 percentage points and triple-cost Sharpe dropped 0.003 to 0.105. Moving five percentage points away from the second budget with fixed weights improved Sharpe but sacrificed growth too.

## Research value

1 + 2 + 1 + 1 — Resizing by risk cut growth along with exposure across two funding models.

## Related techniques

- [Applying a trend filter to hierarchical risk allocations](../techniques/portfolio/cluster-risk-allocation.md)

## Related leads

- [Monthly risk budgets across three strategies](monthly-risk-budgets-across-three-strategies.md)
- [Long-only allocation weights across three strategies](long-only-allocation-weights-across-three-strategies.md)
