# Equity drift after an initial activist stake disclosure

**Lead W010**

A large investor’s stated plans may take several weeks to affect the price after the first public disclosure.

## Proposed rule

Identify initial Schedule 13D filings and exclude amendments. Restrict the eligible historical stock universe to names trading at least 100 million dollars daily on average. Enter at the first regular open after the filing date and hold for 20 to 60 sessions.

## Comparison

Compare the full set with filings whose Item 4 discusses board changes, a sale, strategic alternatives or a spinoff. Match sector and recent performance. Keep the gap before entry separate from returns earned after entry.

## Recorded result

Checking the filing headers eliminated 280 false matches and left 328 target-company events. The next-open test scored −0.06, 0.40 and 0.24 Sharpe at 20, 40 and 60 sessions. The 2008–2014 comparison was negative across horizons, from −0.50 to −0.14. The record does not establish that the proposed daily trading-value threshold was applied.

## Research value

1 + 2 + 1 + 1 — Checking which issuer a filing concerns removed hundreds of spurious events before measuring returns.

## Related techniques

- [Auditing the first observable filing](../techniques/data/filing-time.md)

## Related leads

- [Clusters of nonroutine insider purchases after public disclosure](clusters-of-nonroutine-insider-purchases-after-public-disclosure.md)
- [Cash tender offers after the public filing](cash-tender-offers-after-the-public-filing.md)

## Sources

- [SEC full-text filing search endpoint](https://efts.sec.gov/LATEST/search-index)
- Hedge fund activism and firm outcomes in the 2008 Schedule 13D study · `src-d7ea20e089d0`
