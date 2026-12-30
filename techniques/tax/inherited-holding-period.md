# Tracking actual acquisition and inherited holding time separately

When a model transfers a loss to a replacement long position, it may also transfer time already held. Store the real acquisition date for matching and a separate effective start for classifying a later disposal. Moving the acquisition date backward would change which purchases fall inside future matching windows.

For a scenario that carries elapsed calendar days, compute the transferred duration on the disposed slice before removing it.

```text
inherited_days = loss_date − disposed.effective_start
replacement.acquired = actual_purchase_date
replacement.effective_start = actual_purchase_date − inherited_days
```

Use date arithmetic in the accounting calendar. Apply the inherited duration only to matched units. If two disposed lots supply different durations, preserve separate child lots even when their adjusted per-unit costs happen to agree. Retain the source lot and transferred days for audit.

## Excluding the gap between positions

A synthetic position opens on January 1, 2022 and closes at a loss on January 10, 2023 after 374 days. A replacement opens six days later and closes on February 1 after another 16 days. The model credits 390 days. Starting the clock again would count only 16. Copying the original acquisition date directly would include six days with no position.

For 100 original units bought at $100, sold at $90 and repurchased at $90, the adjusted replacement basis is $100. A final sale at $120 recognizes $2,000. Verify both the amount and its holding-period category. Repeat with an unmatched purchase alongside the replacement and with another deferral to ensure inherited days carry across the chain exactly once.

## Research value

3 + 2 + 2 + 1 — Collapsing acquisition and holding dates can alter both replacement eligibility and the eventual gain category.

## Method reference

- [IRS Publication 550 on investment income, wash sales and contract marks](https://www.irs.gov/publications/p550)

## Project evidence

- [A six-day gap between the original position and its replacement](../../cases/study-inherited-holding-period.md)

## Related techniques

- [Testing a holding period against its calendar anniversary](../tax/calendar-anniversary.md)
- [Splitting a partially matched replacement lot](../tax/partial-basis-split.md)
