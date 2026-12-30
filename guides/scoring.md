# Research value scores

The score estimates how much an experienced researcher would learn from a technique or lead. A routine check can be essential and still score 4/10. A failed experiment can score higher if it reveals a hard-to-find error.

The separate [reproducibility rating](reproducibility.md) tells readers which claims they can check with the supplied inputs. A contextual link alone earns no credit.

Add the four scores below and briefly explain the lesson alongside the score.

- **Non-obviousness (0–4).** Give 0 for standard practice, 1 for a familiar variation, 2 for a subtle detail and 3 for a surprising interaction. Reserve 4 for a mechanism that would surprise even an expert.
- **Practical leverage (0–3).** Give 0 for no usable action, 1 for a narrow adjustment, 2 for a specific test or decision and 3 for a reusable shortcut or a major change in direction.
- **Rediscovery cost (0–2).** Give 0 for routine work, 1 for a targeted test and 2 for a lesson that could take days of investigation. Count the effort of finding the insight independently. A costly backtest can still test an obvious idea.
- **Project evidence (0–1).** Give 1 for an attributable project measurement or recorded regression case. This includes results available only as project reports. A proposal, code inspection alone or an ambiguous result earns 0.

## Technique examples

- [Reference replay](../techniques/simulation/differential-replay.md) earns **4/10** (0 + 3 + 0 + 1). Finding the first differing event is standard practice and works across engines.
- [Block resampling](../techniques/optimization/block-multiplicities.md) earns **9/10** (3 + 3 + 2 + 1). Folding wrapped blocks into session counts replaces repeated copying with matrix multiplication for sums and means. Drawdown still needs the path in order.
- [Shadow ledger](../techniques/cloud/shadow-streams.md) earns **10/10** (4 + 3 + 2 + 1). Moving the second simulator inside the reference engine holds the feed fixed. Four independent comparisons separate observation, sizing, execution and accounting errors.

[Lead examples](lead-scoring.md)
