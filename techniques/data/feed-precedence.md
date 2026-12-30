# Resolving overlapping market feeds with explicit precedence

Choose one market observation for each required interval without allowing a later correction or a change in file order to rewrite past decisions. The rule needs to distinguish competing feeds, revisions within one feed and genuinely missing observations.

## Resolve a bar at a decision cutoff

Normalize instrument, session, bar end, resolution, currency and adjustment basis. Keep competing venue definitions separate unless the strategy explicitly accepts substitution. For each normalized key, apply these steps in order.

1. Exclude versions that were unavailable at the cutoff. For each provider, select the newest eligible revision using its documented sequence. A withdrawal invalidates the row. Identical duplicates can collapse, while conflicting rows with the same revision need a recorded error.
2. Check completeness, price consistency and any required volume or quote fields. An invalid latest revision does not automatically restore an older one.
3. Choose the first valid provider in the frozen priority list. Permit a lower-ranked source only under the declared fallback policy. Log the selected version, unavailable or rejected alternatives and reason for substitution.
4. If no acceptable row remains, emit a missing key. Keep entire rows together so the close and volume describe the same market.

## Mixed windows and late corrections

Suppose a prototype feed supplies 09:31, 09:32 and 09:33 while the preferred consolidated feed supplies only the endpoints. A price feature that accepts the prototype source can use all three, tagging the middle bar. A feature requiring consolidated volume has an incomplete window.

If the preferred 09:32 bar arrives at 09:35, a fresh historical query at 09:36 can select it. The 09:33 decision remains unchanged. Specify separately whether a running indicator rebuilds its window when corrections arrive or retains the values originally consumed.

Shuffle file order and repeat the replay. Require identical winners, fallback counts and decision logs. Compare outcomes with fallback disabled, concentrating on periods when one provider is repeatedly absent.

## Research value

1 + 2 + 1 + 0 — Changing the preferred feed can change the order stream even when both feeds look complete.

## Method reference

- [DissidentAI/OHLCV-1m-PARQUET_1992_2026_MARKET_DATA](https://huggingface.co/datasets/DissidentAI/OHLCV-1m-PARQUET_1992_2026_MARKET_DATA)

## Project evidence

- [Resolving overlapping market feeds with explicit precedence](../../cases/study-feed-precedence.md)

## Related techniques

- [Testing history queries at the decision clock](../data/history-boundary.md)
- [Checking which components ran during a stress window](../validation/stress-coverage.md)
